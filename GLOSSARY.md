# 术语表

学《How-Agentic》过程中遇到的英文术语、音标和简单解释。音标用美式 IPA，按遇到的时间随手补充。

## SSE / 工具调用相关

| 英文 | 音标 | 含义 |
| --- | --- | --- |
| SSE (Server-Sent Events) | /ˌes es ˈiː/，全称 /ˈsɜːrvər sent ɪˈvents/ | 服务器推送事件，一种流式传输方式 |
| stream | /striːm/ | 流；`streaming` /ˈstriːmɪŋ/ 流式的 |
| chunk | /tʃʌŋk/ | 数据块、分片（流式返回的一小段） |
| delta | /ˈdeltə/ | 增量（每块只带变化的部分） |
| content | /ˈkɑːntent/ | 内容（模型最终输出的话） |
| reasoning | /ˈriːzənɪŋ/ | 推理；`reasoning_content` 思考过程内容 |
| finish_reason | /ˈfɪnɪʃ ˈriːzən/ | 结束原因（`stop` / `tool_calls`） |
| tool | /tuːl/ | 工具 |
| call | /kɔːl/ | 调用；`tool_calls` 工具调用请求 |
| function | /ˈfʌŋkʃn/ | 函数 |
| function calling | /ˈfʌŋkʃn ˈkɔːlɪŋ/ | 函数调用（让模型按结构请求工具） |
| argument | /ˈɑːrɡjumənt/ | 参数（实际传入的值）；复数 `arguments` |
| parameter | /pəˈræmɪtər/ | 参数（定义里的参数规则） |
| schema | /ˈskiːmə/ | 模式、结构定义（如 JSON Schema） |
| property | /ˈprɑːpərti/ | 属性；`properties` /ˈprɑːpərtiz/ |
| required | /rɪˈkwaɪərd/ | 必填的 |
| payload | /ˈpeɪloʊd/ | 请求体、载荷（发给接口的 JSON 数据） |
| request / response | /rɪˈkwest/ /rɪˈspɒns/ | 请求 / 响应 |
| header | /ˈhedər/ | 请求头（如 `Authorization`） |
| JSON | /ˈdʒeɪsən/ | 一种轻量数据格式 |
| parse | /pɑːrs/ | 解析（如 `json.loads` 解析字符串） |

## 课程核心词

| 英文 | 音标 | 含义 |
| --- | --- | --- |
| agent | /ˈeɪdʒənt/ | 智能体 |
| Agent Loop | /ˈeɪdʒənt luːp/ | 智能体循环 |
| context | /ˈkɑːntekst/ | 上下文 |
| prompt | /prɑːmpt/ | 提示词；`system prompt` 系统提示词 |
| token | /ˈtoʊkən/ | 词元（模型计费/长度的基本单位） |
| harness | /ˈhɑːrnɪs/ | 运行框架/外围运行系统（第 2 章） |
| registry | /ˈredʒɪstri/ | 登记表（工具登记表） |
| runtime | /ˈrʌntaɪm/ | 运行时 |
| workflow | /ˈwɜːrkfloʊ/ | 工作流（步骤预先写死） |
| trajectory | /trəˈdʒektəri/ | 运行轨迹 |
| cache | /kæʃ/ | 缓存；`KV cache` /ˌkeɪ ˈviː kæʃ/ 键值缓存 |
| idempotent | /ˌaɪdemˈpoʊtənt/ | 幂等的（同一操作重复执行结果一致） |
| idempotency | /ˌaɪdemˈpoʊtənsi/ | 幂等性 |
| retrieval | /rɪˈtriːvl/ | 检索 |
| embedding | /ɪmˈbedɪŋ/ | 嵌入（把文本转成向量） |
| rerank | /ˌriːˈræŋk/ | 重排 |
| MCP | /ˌem siː ˈpiː/ | Model Context Protocol，模型上下文协议 |
| RAG | /ræɡ/ | 检索增强生成（Retrieval-Augmented Generation） |
| LLM | /ˌel el ˈem/ | 大语言模型 |
| API / SDK | /ˌeɪ piː ˈaɪ/ /ˌes diː ˈkeɪ/ | 应用程序接口 / 软件开发工具包 |
| HTTP / URL / DNS | /ˌeɪtʃ tiː tiː ˈpiː/ /ˌjuː ɑːr ˈel/ /ˌdiː en ˈes/ | 网络协议 / 网址 / 域名解析 |

## 工程里常遇到的词

| 英文 | 音标 | 含义 |
| --- | --- | --- |
| timeout | /ˈtaɪmaʊt/ | 超时 |
| retry | /ˌriːˈtraɪ/ | 重试 |
| fallback | /ˈfɔːlbæk/ | 兜底、降级方案 |
| exception | /ɪkˈsepʃn/ | 异常 |
| trace | /treɪs/ | 追踪、轨迹 |
| observability | /əbˌzɜːrvəˈbɪləti/ | 可观测性 |
| latency | /ˈleɪtənsi/ | 延迟 |
| throughput | /ˈθruːpʊt/ | 吞吐量 |
| quota | /ˈkwoʊtə/ | 配额、额度 |
| credential | /krəˈdenʃl/ | 凭据（密钥等） |
| authentication / authorization | /ɔːˌθentɪˈkeɪʃn/ /ˌɔːθərəˈzeɪʃn/ | 认证（你是谁）/ 授权（你能做什么） |
| redirect | /ˌriːdəˈrekt/ | 重定向 |
| sandbox | /ˈsændbɒks/ | 沙箱 |
| orchestration | /ˌɔːrkɪˈstreɪʃn/ | 编排 |
| inference | /ˈɪnfərəns/ | 推理（模型运行生成结果） |
| fine-tuning | /ˌfaɪn ˈtjuːnɪŋ/ | 微调 |
| benchmark | /ˈbentʃmɑːrk/ | 基准测试 |
| state | /steɪt/ | 状态 |
