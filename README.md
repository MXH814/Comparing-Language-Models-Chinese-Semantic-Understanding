# HW3 ModelScope 大语言模型部署体验

本目录用于完成“人工智能导论”第 3 次作业：在 ModelScope 魔搭平台部署并测试 2-3 个大语言模型，提交公开可访问链接、部署/测试截图和横向对比报告。

## 文件说明

- `setup_modelscope_cpu.sh`: 魔搭 CPU Notebook 环境安装脚本。
- `download_models.sh`: 推荐模型的 `git clone` 下载命令。一次只下载一个模型，避免磁盘不足。
- `run_inference.py`: 统一推理脚本，支持 Qwen、ChatGLM、Baichuan 等本地模型目录。
- `prompts.json`: 作业要求中的 5 个中文语义理解测试题。
- `outputs/`: 保存模型回答 JSONL 结果。
- `screenshots/`: 放置 git clone、部署完成、问答结果截图。
- `report_builder.py`: 生成报告草稿 DOCX。

## 魔搭 Notebook 操作步骤

1. 登录 [ModelScope](https://www.modelscope.cn/home)，绑定阿里云账号并启动免费 CPU Notebook。
2. 打开 Terminal，进入工作目录：

   ```bash
   cd /mnt/workspace
   ```

3. 上传或复制本目录到 Notebook，然后安装环境：

   ```bash
   bash setup_modelscope_cpu.sh
   ```

4. 下载模型。建议每次只保留一个 6B/7B 模型：

   ```bash
   cd /mnt/data
   git clone https://www.modelscope.cn/qwen/Qwen-7B-Chat.git
   # 或
   git clone https://www.modelscope.cn/ZhipuAI/chatglm3-6b.git
   # 或
   git clone https://www.modelscope.cn/baichuan-inc/Baichuan-13B-Chat.git
   ```

5. 运行测试并保存输出：

   ```bash
   cd /mnt/workspace/hw3_modelscope
   python run_inference.py --model-path /mnt/data/Qwen-7B-Chat --model-name Qwen-7B-Chat --prompts prompts.json --output outputs/qwen.jsonl
   python run_inference.py --model-path /mnt/data/chatglm3-6b --model-name ChatGLM3-6B --prompts prompts.json --output outputs/chatglm3.jsonl
   python run_inference.py --model-path /mnt/data/Baichuan-13B-Chat --model-name Baichuan-13B-Chat --prompts prompts.json --output outputs/baichuan.jsonl
   ```

6. 截图要求：

   - `screenshots/01_git_clone.png`: 模型仓库 clone 成功或模型目录存在的截图。
   - `screenshots/02_deploy_run.png`: 推理脚本加载模型并开始运行的截图。
   - `screenshots/03_qwen_result.png`: Qwen 问答测试结果截图。
   - `screenshots/04_chatglm_result.png`: ChatGLM 问答测试结果截图。
   - `screenshots/05_baichuan_result.png`: Baichuan 问答测试结果截图。

7. 在魔搭项目页设置公开访问，复制公开链接，替换报告中的“待填写公开链接”。

## 提交前检查

- 报告文件名改为 `hw3_学号_姓名.docx`。
- 报告中包含公开可访问链接。
- 报告中包含部署或 git clone 截图。
- 报告中包含问答测试截图。
- 横向对比分析覆盖准确性、推理过程、中文歧义理解、输出稳定性和资源体验。
