package main

import (
	"bytes"
	"crypto/ecdsa"
	"crypto/rand"
	"crypto/sha256"
	"didserver_local/crypto"
	"didserver_local/httpclient"
	"encoding/hex"
	"encoding/json"
	"fmt"
	"io/ioutil"
	"mime/multipart"
	"net/http"
	"time"

	"github.com/gin-gonic/gin"
)

const KEY_STORE_PATH = "./keystore"

type DiDQuery struct {
	DID string `json:"IMSI"`
}

type didDocument struct {
	Id string
	Pk string
}

type sigResponse struct {
	Signature string `json:"signature"`
	Status    string `json:"status"`
}

// 需要自己更改的http端口！！！！！！！！！！！！！
var pathHttp = "127.0.0.1:8004"
var listenpath = "127.0.0.1:8008"

// 发送message请求签名
func sig_request(message string) string {
	response, err := httpclient.SendPOST("http://"+pathHttp+"/dper/signaturereturn", "application/json", []byte(message))
	if err != nil {
		fmt.Println("Error:", err)

	}
	fmt.Println("POST Response:", response)

	var respSignData sigResponse
	err = json.Unmarshal([]byte(response), &respSignData)
	if err != nil {
		panic(err)
	}
	sign := respSignData.Signature
	return sign
}

// did生成

func document_generate(imsi string, privateKey *ecdsa.PrivateKey, address string) didDocument {
	var diddocument didDocument
	hash := sha256.Sum256([]byte(imsi))

	signature, _ := crypto.Sign(hash[:], privateKey)

	// 将哈希值转换为十六进制字符串
	signString := hex.EncodeToString(signature[:])

	diddocument.Id = "DID:IMSI:" + signString
	diddocument.Pk = address
	return diddocument
}

type TransTemp struct {
	// head
	TxID      string
	Sender    string
	Nonce     uint64
	Version   string
	LifeTime  uint8 // the max lagging versions after the current one
	Signature []byte

	//body
	Contract string
	Function string
	Args     []string // function argument
}

type AccountResponse struct {
	Code int `json:"code"`
	Data struct {
		Accounts []string `json:"accounts"`
	} `json:"data"`
	Msg string `json:"msg"`
}

var dq DiDQuery

func sendFormDataRequest2(url, address, key1Value string) {
	body := &bytes.Buffer{}
	writer := multipart.NewWriter(body)

	// Add fields to the form
	_ = writer.WriteField("account", address)
	_ = writer.WriteField("password", key1Value)
	_ = writer.Close()

	req, err := http.NewRequest("POST", url, body)
	if err != nil {
		fmt.Println("Error:", err)
		return
	}
	req.Header.Set("Content-Type", writer.FormDataContentType())

	client := &http.Client{}
	resp, err := client.Do(req)
	if err != nil {
		fmt.Println("Error:", err)
		return
	}
	defer resp.Body.Close()

	// Read and print the response
	respBody, _ := ioutil.ReadAll(resp.Body)
	fmt.Println("POST Response:", string(respBody))
}

func sendFormDataRequest3(url, key1, value1, key2, value2, key3, value3 string) {
	body := &bytes.Buffer{}
	writer := multipart.NewWriter(body)

	// Add fields to the form
	_ = writer.WriteField(key1, value1)
	_ = writer.WriteField(key2, value2) // Corrected here
	_ = writer.WriteField(key3, value3) // Corrected here
	_ = writer.Close()

	req, err := http.NewRequest("POST", url, body)
	if err != nil {
		fmt.Println("Error:", err)
		return
	}
	req.Header.Set("Content-Type", writer.FormDataContentType())

	client := &http.Client{}
	resp, err := client.Do(req)
	if err != nil {
		fmt.Println("Error:", err)
		return
	}
	defer resp.Body.Close()

	// Read and print the response
	respBody, _ := ioutil.ReadAll(resp.Body)
	fmt.Println("POST Response:", string(respBody))
}

func sendFormDataRequest4(url, key1, value1, key2, value2 string) {
	body := &bytes.Buffer{}
	writer := multipart.NewWriter(body)

	// Add fields to the form
	_ = writer.WriteField(key1, value1)
	_ = writer.WriteField(key2, value2) // Corrected here
	_ = writer.Close()

	req, err := http.NewRequest("POST", url, body)
	if err != nil {
		fmt.Println("Error:", err)
		return
	}
	req.Header.Set("Content-Type", writer.FormDataContentType())

	client := &http.Client{}
	resp, err := client.Do(req)
	if err != nil {
		fmt.Println("Error:", err)
		return
	}
	defer resp.Body.Close()

	// Read and print the response
	respBody, _ := ioutil.ReadAll(resp.Body)
	fmt.Println("POST Response:", string(respBody))
}

func main() {
	// ds := core.NewDIDService(KEY_STORE_PATH)
	r := gin.Default()
	var totalDuration time.Duration

	r.POST("/hello", func(c *gin.Context) {
		//开始时间记录
		start := time.Now()
		elapsed := time.Since(start)
		totalDuration += elapsed
		fmt.Printf("收到imsi: %s\n", elapsed)

		byteArray, err := ioutil.ReadAll(c.Request.Body)
		if err != nil {
			c.String(http.StatusBadRequest, "Error reading request body")
			return
		}

		fmt.Printf("byteArray is %s\n", byteArray)

		err = json.Unmarshal(byteArray, &dq)
		if err != nil {
			c.String(http.StatusBadRequest, "Error parsing request body")
			return
		}
		elapsed = time.Since(start)
		totalDuration += elapsed
		fmt.Printf("解析得到imsi: %s\n", elapsed)

		// dq.DID = "208950000000031"

		fmt.Println("IMSI is :")
		fmt.Println(dq.DID)

		// ================== UDID IE 测试 ==================
		//生成对应长度的字节
		account0 := 400 / 2
		account := account0 - 5
		randomBytes := make([]byte, account)
		_, err = rand.Read(randomBytes)
		hexStr := hex.EncodeToString(randomBytes)
		hexStr = "\"Id\":\"DIDU:IMSI:" + hexStr + "\""
		fmt.Printf("UDID length: %i, UDID is: %s,", len(hexStr), hexStr)
		c.String(http.StatusOK, hexStr)
		elapsed = time.Since(start)
		totalDuration += elapsed
		fmt.Printf("返回diddocument时间: %s\n", elapsed)

	})
	// 最早这里是8080
	if err := r.Run(":8080"); err != nil {
		panic(err)
	}
}
