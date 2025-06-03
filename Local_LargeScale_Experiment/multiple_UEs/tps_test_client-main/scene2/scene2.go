package main

import (
	"bytes"
	"dper/accounts" // 请根据实际路径修改
	"dper/common"
	"dper/crypto"
	"dper/crypto/keys"
	"encoding/csv"
	"fmt"
	"io/ioutil"
	"log"
	"mime/multipart"
	"net/http"
	"os"
	"regexp"
	"time"
)

var (
	signatureDuration       time.Duration
	addressDuration         time.Duration
	signProcessDuration     time.Duration
	messageTransmitDuration time.Duration
	returntimeDuration      time.Duration

	returnTime          time.Time
	messageReceivedTime time.Time
	signatureDoneTime   time.Time
)

// 模拟服务端
func handleSignature(w http.ResponseWriter, r *http.Request) {
	// start := time.Now()
	if r.Method != http.MethodPost {
		http.Error(w, "仅支持POST方法", http.StatusMethodNotAllowed)
		return
	}

	err := r.ParseMultipartForm(10 << 20) // 解析表单，最大内存限制为10MB
	if err != nil {
		http.Error(w, "解析表单失败", http.StatusInternalServerError)
		log.Printf("解析表单失败: %v", err)
		return
	}

	// 从表单中获取DID
	did := r.FormValue("DID")
	if did == "" {
		http.Error(w, "缺少DID字段", http.StatusBadRequest)
		log.Printf("缺少DID字段")
		return
	}
	fmt.Println("收到DID:", did)

	// 从表单中获取signature
	signature := r.FormValue("signature")
	if signature == "" {
		http.Error(w, "缺少signature字段", http.StatusBadRequest)
		log.Printf("缺少signature字段")
		return
	}
	fmt.Printf("收到签名: %x\n", signature)

	startTime := time.Now() // 记录获取地址开始时间

	// 获取地址
	address, err := getAddress(did)

	if err != nil {
		http.Error(w, "获取地址失败", http.StatusInternalServerError)
		log.Printf("获取地址失败: %v", err)
		return
	}

	// 提取16进制地址
	newaddress := extractHexAddress(address)
	fmt.Println("提取的地址:", newaddress)
	duration := time.Since(startTime) // 计算耗时

	startTime2 := time.Now() // 记录验证签名开始时间
	// 验证签名
	message := []byte("Hello, this is a test message.")
	msg := common.BytesToHash(message)
	sig := []byte(signature)
	add := common.HexToAddress(newaddress)
	ok, err := crypto.SignatureValid(add, sig, msg)
	if err != nil {
		http.Error(w, "验证签名失败", http.StatusInternalServerError)
		log.Printf("验证签名失败: %v", err)
		return
	}

	if ok {
		fmt.Println("签名验证成功")
		w.WriteHeader(http.StatusOK)
		w.Write([]byte("签名验证成功"))
		// 如果签名验证成功，向客户端发送验证成功消息
		returnTime = time.Now()
		go sendResultToClient("验证成功") // 可根据需要调整内容
		returntimeDuration = time.Since(returnTime)
	} else {
		fmt.Println("签名验证失败")
		w.WriteHeader(http.StatusUnauthorized)
		w.Write([]byte("签名验证失败"))

	}
	elapsed := time.Since(startTime2)
	fmt.Printf("签名验证时间: %s\n", elapsed)
	addressDuration = duration    // 获取地址耗时
	signProcessDuration = elapsed // 签名处理总时间

}

func getAddress(did string) (string, error) {
	url := "http://127.0.0.1:8001/dper/getaddress"
	method := "POST"

	payload := &bytes.Buffer{}
	writer := multipart.NewWriter(payload)
	err := writer.WriteField("DID", did)
	if err != nil {
		return "", fmt.Errorf("创建表单字段失败: %w", err)
	}
	err = writer.Close()
	if err != nil {
		return "", fmt.Errorf("关闭写入器失败: %w", err)
	}

	client := &http.Client{}
	req, err := http.NewRequest(method, url, payload)
	if err != nil {
		return "", fmt.Errorf("创建请求失败: %w", err)
	}
	req.Header.Set("Content-Type", writer.FormDataContentType())

	res, err := client.Do(req)
	if err != nil {
		return "", fmt.Errorf("发送请求失败: %w", err)
	}
	defer res.Body.Close()

	body, err := ioutil.ReadAll(res.Body)
	if err != nil {
		return "", fmt.Errorf("读取响应失败: %w", err)
	}
	return string(body), nil
}

func extractHexAddress(address string) string {
	re := regexp.MustCompile(`[a-fA-F0-9]{40}`)
	match := re.FindString(address)
	if match != "" {
		return match
	}
	return ""
}

// 客户端处理接收消息并签名
func handleReceive(w http.ResponseWriter, r *http.Request) {

	if r.Method != http.MethodPost {
		http.Error(w, "仅支持POST方法", http.StatusMethodNotAllowed)
		return
	}

	err := r.ParseMultipartForm(10 << 20) // 解析表单，最大内存限制为10MB
	if err != nil {
		http.Error(w, "解析表单失败", http.StatusInternalServerError)
		log.Printf("解析表单失败: %v", err)
		return
	}

	message := r.FormValue("message")
	if message == "" {
		http.Error(w, "缺少message字段", http.StatusBadRequest)
		log.Printf("缺少message字段")
		return
	}
	fmt.Println("收到消息:", message)
	messageTransmitDuration = time.Since(messageReceivedTime) //发送完毕

	startTime := time.Now() // 记录签名开始时间

	// 初始化 KeyStore
	keyStoreDir := "../100keys/keystore" // 请根据实际路径修改
	keyStore := keys.NewKeyStorePlain(keyStoreDir)

	// 创建 Manager 实例
	manager := accounts.NewManager(keyStore)

	// 获取账户列表
	accounts, err := manager.Accounts()
	if err != nil {
		log.Fatalf("获取账户失败: %v", err)
	}

	if len(accounts) == 0 {
		log.Fatal("未找到账户")
	}

	// 使用第一个账户进行签名
	account := accounts[0]

	add := account.Address.Hex()
	fmt.Printf("地址: %s\n", add)

	// 解锁账户（假设使用密码 ""）
	err = manager.Unlock(account.Address, "")
	if err != nil {
		log.Fatalf("解锁账户失败: %v", err)
	}

	// 对消息进行哈希处理
	hash := common.BytesToHash([]byte(message))

	signature, err := manager.SignHash(account, hash)

	duration := time.Since(startTime) // 计算签名耗时

	if err != nil {
		log.Fatalf("签名消息失败: %v", err)
	}
	fmt.Printf("签名耗时: %v\n", duration)

	// 创建 form-data 请求发送回服务器
	var buffer bytes.Buffer
	writer := multipart.NewWriter(&buffer)

	// 添加签名字段
	signatureField, err := writer.CreateFormField("signature")
	if err != nil {
		log.Fatalf("创建签名字段失败: %v", err)
	}
	_, err = signatureField.Write(signature)
	if err != nil {
		log.Fatalf("写入签名失败: %v", err)
	}

	// 添加 DID 字段
	didField, err := writer.CreateFormField("DID")
	if err != nil {
		log.Fatalf("创建 DID 字段失败: %v", err)
	}
	did := "DID:000000" // 请根据实际需求修改 DID
	_, err = didField.Write([]byte(did))
	if err != nil {
		log.Fatalf("写入 DID 失败: %v", err)
	}

	// 结束 multipart writer
	err = writer.Close()
	if err != nil {
		log.Fatalf("关闭 writer 失败: %v", err)
	}

	// 发送签名到服务器
	serverURL := "http://127.0.0.1:8080/signature"
	req, err := http.NewRequest("POST", serverURL, &buffer)
	if err != nil {
		log.Fatalf("创建请求失败: %v", err)
	}
	req.Header.Set("Content-Type", writer.FormDataContentType())

	client := &http.Client{}
	resp, err := client.Do(req)
	if err != nil {
		log.Fatalf("发送签名失败: %v", err)
	}
	defer resp.Body.Close()

	if resp.StatusCode == http.StatusOK {
		fmt.Println("签名已发送到服务器并成功验证")
	} else {
		log.Fatalf("服务器返回错误状态: %v", resp.Status)
	}
	signatureDuration = duration // 签名耗时

}

func main() {

	// 启动客户端监听接收消息的端口
	go func() {
		http.HandleFunc("/receive", handleReceive)
		http.HandleFunc("/result", handleResult)

		fmt.Println("客户端在 :8081 端口监听接收消息请求")
		log.Fatal(http.ListenAndServe(":8081", nil))
	}()
	time.Sleep(1 * time.Second)
	// 启动服务器监听签名请求
	http.HandleFunc("/signature", handleSignature)

	go http.ListenAndServe(":8080", nil)

	start := time.Now()
	fmt.Println("服务端在 :8080 端口监听签名请求")
	clientURL := "http://127.0.0.1:8081/receive"
	message := []byte("Hello, this is a test message.")

	messageReceivedTime = time.Now() //发送消息

	payload := &bytes.Buffer{}
	writer := multipart.NewWriter(payload)
	err := writer.WriteField("message", string(message))
	if err != nil {
		log.Fatalf("创建消息字段失败: %v", err)
	}
	err = writer.Close()
	if err != nil {
		log.Fatalf("关闭写入器失败: %v", err)
	}

	client := &http.Client{}
	req, err := http.NewRequest("POST", clientURL, payload)
	if err != nil {
		log.Fatalf("创建请求失败: %v", err)
	}
	req.Header.Set("Content-Type", writer.FormDataContentType())

	resp, err := client.Do(req)

	if err != nil {
		log.Fatalf("发送消息失败: %v", err)
	}
	defer resp.Body.Close()

	if resp.StatusCode == http.StatusOK {
		fmt.Println("消息已发送到客户端")
	} else {
		log.Fatalf("客户端返回错误状态: %v", resp.Status)
	}

	elapsed := time.Since(start)
	fmt.Printf("整个流程总时间: %s\n", elapsed)

	// 调用 CSV 写入函数
	writeTimingsToCSV(signatureDuration.String(), addressDuration.String(), signProcessDuration.String(), elapsed.String(), messageTransmitDuration.String(), returntimeDuration.String())

}

func writeTimingsToCSV(signatureTime, addressTime, totalSignatureTime, totalProcessTime, msgTime, returnTime string) {
	// 创建 CSV 文件
	file, err := os.Create("timings.csv")
	if err != nil {
		log.Fatalf("创建 CSV 文件失败: %v", err)
	}
	defer file.Close()

	writer := csv.NewWriter(file)
	defer writer.Flush()

	// 写入表头
	headers := []string{"Signature Time", "Address Retrieval Time", "Signature Processing Time", "Message Sending Time_POST", "Verification Success Response Time_POST", "Total Process Time"}
	if err := writer.Write(headers); err != nil {
		log.Fatalf("写入表头失败: %v", err)
	}

	// 写入数据
	record := []string{signatureTime, addressTime, totalSignatureTime, msgTime, returntimeDuration.String(), totalProcessTime}
	if err := writer.Write(record); err != nil {
		log.Fatalf("写入数据失败: %v", err)
	}

	log.Println("耗时数据已成功写入 timings.csv")
}

func sendResultToClient(result string) {
	clientURL := "http://127.0.0.1:8081/result" // 客户端监听的接口地址
	payload := &bytes.Buffer{}
	writer := multipart.NewWriter(payload)

	err := writer.WriteField("result", result)
	if err != nil {
		log.Printf("创建字段失败: %v", err)
		return
	}
	err = writer.Close()
	if err != nil {
		log.Printf("关闭 writer 失败: %v", err)
		return
	}

	req, err := http.NewRequest("POST", clientURL, payload)
	if err != nil {
		log.Printf("创建请求失败: %v", err)
		return
	}
	req.Header.Set("Content-Type", writer.FormDataContentType())

	client := &http.Client{}
	resp, err := client.Do(req)
	if err != nil {
		log.Printf("发送验证结果失败: %v", err)
		return
	}
	defer resp.Body.Close()

	if resp.StatusCode == http.StatusOK {
		log.Println("验证结果已成功发送给客户端")
	} else {
		log.Printf("客户端返回错误状态: %v", resp.Status)
	}
}

func handleResult(w http.ResponseWriter, r *http.Request) {
	if r.Method != http.MethodPost {
		http.Error(w, "仅支持POST方法", http.StatusMethodNotAllowed)
		return
	}

	err := r.ParseMultipartForm(10 << 20)
	if err != nil {
		http.Error(w, "解析表单失败", http.StatusInternalServerError)
		log.Printf("解析表单失败: %v", err)
		return
	}

	result := r.FormValue("result")
	if result == "" {
		http.Error(w, "缺少result字段", http.StatusBadRequest)
		log.Printf("缺少result字段")
		return
	}

	fmt.Printf("服务端返回的验证结果: %s\n", result)
	w.WriteHeader(http.StatusOK)
}
