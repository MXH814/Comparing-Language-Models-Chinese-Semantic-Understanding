#!/usr/bin/env bash
set -euo pipefail

cd /mnt/data

echo "一次最好只下载一个模型，避免 CPU Notebook 磁盘不足。"
echo "取消需要下载的模型命令前的注释后运行本脚本。"

# Qwen
# git clone https://www.modelscope.cn/qwen/Qwen-7B-Chat.git

# ChatGLM
# git clone https://www.modelscope.cn/ZhipuAI/chatglm3-6b.git

# Baichuan
# git clone https://www.modelscope.cn/baichuan-inc/Baichuan-13B-Chat.git
