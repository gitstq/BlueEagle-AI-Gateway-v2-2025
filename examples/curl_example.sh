#!/bin/bash
# ============================================================
# BlueEagle AI Gateway - curl 调用示例
# BlueEagle AI Gateway - curl Example
#
# 使用方法 | Usage:
#     chmod +x curl_example.sh
#     ./curl_example.sh
#
# 官方网站 | Official Website: https://ahg.codes
# ============================================================

# 配置你的 API Key | Set your API Key
API_KEY="YOUR_API_KEY"
BASE_URL="https://ahg.codes/v1"

echo "🦅 BlueEagle AI Gateway - curl Examples"
echo "🌐 Base URL: ${BASE_URL}"
echo ""

# ============================================
# 示例1: 基础对话 | Basic Chat Completion
# ============================================
echo "=========================================="
echo "Example 1: Basic Chat Completion | 基础对话"
echo "=========================================="

curl -s "${BASE_URL}/chat/completions" \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer ${API_KEY}" \
  -d '{
    "model": "gpt-4o",
    "messages": [
      {
        "role": "user",
        "content": "Hello, BlueEagle AI Gateway!"
      }
    ],
    "temperature": 0.7
  }' | python3 -m json.tool 2>/dev/null || echo "Response received. Install python3 for formatted output."

echo ""
echo ""

# ============================================
# 示例2: Claude模型调用 | Claude Model
# ============================================
echo "=========================================="
echo "Example 2: Claude 3.5 Sonnet | Claude模型"
echo "=========================================="

curl -s "${BASE_URL}/chat/completions" \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer ${API_KEY}" \
  -d '{
    "model": "claude-3-5-sonnet-20241022",
    "messages": [
      {
        "role": "user",
        "content": "What makes BlueEagle AI Gateway special?"
      }
    ],
    "temperature": 0.7
  }' | python3 -m json.tool 2>/dev/null || echo "Response received."

echo ""
echo ""

# ============================================
# 示例3: 流式输出 | Streaming
# ============================================
echo "=========================================="
echo "Example 3: Streaming | 流式输出"
echo "=========================================="

curl -s "${BASE_URL}/chat/completions" \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer ${API_KEY}" \
  -d '{
    "model": "gpt-4o-mini",
    "messages": [
      {
        "role": "user",
        "content": "用一句话介绍蓝鹰AI网关。"
      }
    ],
    "stream": true
  }'

echo ""
echo ""

# ============================================
# 示例4: 查看可用模型列表 | List Available Models
# ============================================
echo "=========================================="
echo "Example 4: List Models | 查看模型列表"
echo "=========================================="

curl -s "${BASE_URL}/models" \
  -H "Authorization: Bearer ${API_KEY}" | python3 -m json.tool 2>/dev/null || echo "Response received."

echo ""
echo "✅ 所有示例运行完成 | All examples completed!"
echo "🌐 更多信息 | More info: https://ahg.codes"
