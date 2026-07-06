/**
 * BlueEagle AI Gateway - Node.js 调用示例
 * BlueEagle AI Gateway - Node.js Example
 *
 * 安装依赖 | Install dependencies:
 *     npm install openai
 *
 * 使用方法 | Usage:
 *     node node_example.js
 *
 * 官方网站 | Official Website: https://ahg.codes
 */

import OpenAI from 'openai';

// ============================================
// 配置你的 API Key
// Set your API Key
// ============================================
const API_KEY = 'YOUR_API_KEY';
const BASE_URL = 'https://ahg.codes/v1';

// 初始化客户端 | Initialize client
const client = new OpenAI({
  apiKey: API_KEY,
  baseURL: BASE_URL,
});

// ============================================
// 基础对话示例 | Basic Chat Completion Example
// ============================================
async function chatCompletionExample() {
  console.log('='.repeat(50));
  console.log('Chat Completion Example | 对话示例');
  console.log('='.repeat(50));

  const response = await client.chat.completions.create({
    model: 'gpt-4o',
    messages: [
      { role: 'system', content: 'You are a helpful assistant.' },
      { role: 'user', content: 'Hello, BlueEagle AI Gateway!' },
    ],
    temperature: 0.7,
    max_tokens: 1024,
  });

  console.log(`Model: ${response.model}`);
  console.log(`Response: ${response.choices[0].message.content}`);
  console.log(`Tokens - Input: ${response.usage.prompt_tokens}, Output: ${response.usage.completion_tokens}`);
  console.log();
}

// ============================================
// 流式输出示例 | Streaming Example
// ============================================
async function streamingExample() {
  console.log('='.repeat(50));
  console.log('Streaming Example | 流式输出示例');
  console.log('='.repeat(50));

  const stream = await client.chat.completions.create({
    model: 'gpt-4o',
    messages: [
      { role: 'user', content: '用一句话介绍蓝鹰AI网关。' },
    ],
    stream: true,
    temperature: 0.7,
  });

  process.stdout.write('Stream: ');
  for await (const chunk of stream) {
    const content = chunk.choices[0]?.delta?.content;
    if (content) {
      process.stdout.write(content);
    }
  }
  console.log('\n');
}

// ============================================
// Claude模型调用示例 | Claude Model Example
// ============================================
async function claudeExample() {
  console.log('='.repeat(50));
  console.log('Claude Model Example | Claude模型示例');
  console.log('='.repeat(50));

  const response = await client.chat.completions.create({
    model: 'claude-3-5-sonnet-20241022',
    messages: [
      { role: 'system', content: 'You are a helpful assistant.' },
      { role: 'user', content: 'What makes BlueEagle AI Gateway special?' },
    ],
    temperature: 0.7,
    max_tokens: 1024,
  });

  console.log(`Model: ${response.model}`);
  console.log(`Response: ${response.choices[0].message.content}`);
  console.log();
}

// ============================================
// 运行示例 | Run examples
// ============================================
async function main() {
  console.log('🦅 BlueEagle AI Gateway - Node.js Examples');
  console.log(`🌐 Base URL: ${BASE_URL}`);
  console.log(`🔑 API Key: ${API_KEY.slice(0, 8)}...`);
  console.log();

  await chatCompletionExample();
  // await streamingExample();    // 取消注释以启用 | Uncomment to enable
  // await claudeExample();       // 取消注释以启用 | Uncomment to enable

  console.log('✅ 示例运行完成 | Examples completed!');
  console.log('🌐 更多信息 | More info: https://ahg.codes');
}

main().catch(console.error);
