# ModelRoute

一个基于Flask的API路由转发服务，用于将OpenAI协议的请求根据配置转发到不同的模型提供商，并自动处理每日使用上限。
这是您的AI请求调度员，身兼数职：流量警察、资源管家和外交官，确保您的请求总能找到最合适的模型提供商！

## 🌟 功能特点

- 🗝️ 支持多API密钥管理——就像拥有多个VIP通行证，但更安全（希望如此）
- 🌐 支持多模型提供商（如OpenRouter、ModelScope等）——不把所有鸡蛋放在一个篮子里，除非那个篮子特别靠谱
- 📊 自动处理每日使用上限（按请求次数或token数量）——比您还关心您的预算，堪称AI界的记账小能手
- 🤖 支持OpenAI兼容的API协议——让您感觉就像在和OpenAI聊天，只是背后可能藏着别的AI
- 🕰️ 自动重置每日使用统计——每天醒来都是新的开始，昨天的限额欠债就让它随风而去吧
- 🧠 智能路由——根据配置自动选择最佳路径，比导航软件还懂您的需求

## 🏗️ 架构设计

项目主要由以下几个文件组成，它们各司其职，共同打造了这个精巧的请求转发系统：

- `modelroute.py`: Flask主应用文件，定义了路由和请求处理逻辑——系统的总指挥
- `openai_v1.py`: Flask蓝图，处理/v1/chat/completions/路径的请求——专门接待OpenAI协议客人的门童
- `get_data.py`: 数据管理模块，负责读取和写入配置文件data.json，处理使用限制——严谨的管家，记着每个人用了多少资源
- `data.json`: 主配置文件，存储API密钥、提供商信息和使用限制——所有秘密的藏宝图

## 🚀 使用方法

### 1. 配置文件准备

复制data.json.example为data.json，并根据需要修改配置：

```bash
cp data.json.example data.json
```

### 2. 配置说明

- `api_key`: 允许访问的API密钥列表——谁可以进这个派对的邀请名单
- `providers`: 不同模型提供商的配置，包括API密钥和基础URL——您的合作餐厅清单，知道去哪能吃到想要的菜
- `keys_data`: 每个API密钥的模型访问权限和使用限制——每个客人的饮食偏好和预算限额
  - `models_list`: 该密钥可以访问的模型列表——允许点的菜品清单
  - `models`: 具体模型的路由配置
    - `providers`: 目标提供商——这道菜要去哪家餐厅做
    - `model_name`: 在目标提供商处使用的模型名称——具体的菜品名称
    - `type`: 限制类型（request按请求次数，token按token数量）——是按盘数收费还是按重量收费
    - `limit`: 使用上限——今天的饮食预算
    - `use`: 当前已使用量（由系统自动更新）——已经花了多少钱，系统会贴心地帮您记账

### 3. 运行服务

```bash
python modelroute.py
```

服务会询问你在哪里运行。如果端口被占用，系统不会自动换端口——它只会默默地失败，就像一个内向的程序员。

### 4. 发送请求

向服务发送与OpenAI API兼容的请求，就像在使用OpenAI，但背后可能完全不一样：

```bash
curl http://localhost:5000/v1/chat/completions/ \
  -H "Authorization: Bearer aaaa" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "qwen",
    "messages": [
      {"role": "user", "content": "Hello!"}
    ]
  }'
```


如果返回"OK"，恭喜！您的调度员正在岗位上辛勤工作。如果返回错误，可能需要检查服务是否运行，或者给它一点时间启动。

## 🛡️ 安全说明

- 🔐 请确保data.json文件不包含在版本控制系统中，或仅包含示例配置——不要把您的API密钥当成公开的诗歌分享
- 🏦 在生产环境中，建议使用更安全的密钥存储方式，如环境变量或密钥管理服务——data.json适合开发，但生产环境需要更坚固的保险箱
- 🛑 服务默认不包含身份验证机制，请在反向代理层添加必要的安全措施——就像不要只用纱门保护您的豪宅
- 📅 自动重置在每天开始时进行——系统会检查日期并重置计数器，所以确保您的服务器时间准确，否则系统可能会困惑今天到底是星期几

## 📦 依赖

- 🐍 Python 3.x（最好是3.7+，让您的代码也能享受现代生活）
- 🍃 Flask（轻量级但强大的Web框架）
- 📦 requests（Python的HTTP请求瑞士军刀）

## 📚 示例配置

想看一个充满想象力的配置示例？这里有一个虚构但完整的data.json配置：

```json
{
  "date": "2025-08-30",
  "api_key": ["dev-key-123", "prod-key-456"],
  "providers_list": ["openrouter", "modelscope"],
  "providers": {
    "openrouter": {
      "api_key": "or-sk-xxxxxx",
      "api_base_url": "https://openrouter.ai/api/v1",
      "type": "OpenAI"
    },
    "modelscope": {
      "api_key": "ms-sk-xxxxxx",
      "api_base_url": "https://modelscope.cn/api/v1",
      "type": "OpenAI"
    }
  },
  "keys_data": {
    "dev-key-123": {
      "models_list": ["qwen", "deepseek"],
      "models": {
        "qwen": [
          {
            "providers": "openrouter",
            "model_name": "Qwen/qwen-2.5:free",
            "type": "request",
            "limit": 100,
            "use": 0
          }
        ],
        "deepseek": [
          {
            "providers": "modelscope",
            "model_name": "Deepseek/deepseek-r1",
            "type": "token",
            "limit": 1000000,
            "use": 0
          }
        ]
      }
    }
  }
}
```

## 🤔 常见问题

**Q: 为什么我的请求被拒绝了？**
A: 可能的原因有：API密钥错误、模型不支持、当日限额已用完。检查data.json中的配置，确保一切匹配。

**Q: 如何添加新的模型提供商？**
A: 在data.json的providers对象中添加新的条目，然后在keys_data中为相应的API密钥配置模型路由。

**Q: 服务能处理流式响应吗？**
A: 是的！系统会自动识别请求中的stream参数并相应处理，就像它天生就懂得察言观色。

**Q: 使用统计准确吗？**
A: 对于按请求次数限制，统计非常准确。对于按token数量限制，由于无法精确知道每个响应的token数，系统目前按请求计数，未来可能需要改进。

## 🛠️ 未来计划的功能

- 使用api控制文件。

- 提供web面板修改配置文件。

- 优化调用的分配，添加权重机制。

- 更多有意思的功能欢迎提issue！

## 🛠️ 开发建议

- 在开发新功能时，先在data.json.backup中试验配置
- 使用不同的API密钥进行测试，避免影响生产配置
- 定期备份data.json，因为意外总是发生在最不经意的时候
- 监控服务日志，了解请求处理情况和潜在问题

## 📢 鸣谢

特别感谢所有开源社区的贡献者，以及那些不断推动AI技术发展的开发者们。也感谢您选择使用ModelRoute，愿您的AI请求永远畅通无阻！

还有Claude Code 和它的好搭档Claude Code Router（太好用了你知道吗）！

*ModelRoute——让AI请求找到回家的路*
