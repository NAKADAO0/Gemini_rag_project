# RAG Project with Google Gemini & ChromaDB

这是一个基于 Google Gemini 大模型和 ChromaDB 向量数据库实现的 RAG (检索增强生成) 演示项目。该项目展示了如何构建一个本地知识库问答系统，能够根据提供的 Markdown 文档回答相关问题。

## ✨ 功能特性

- **智能文档切分**: 使用 LangChain 的 `RecursiveCharacterTextSplitter` 对 Markdown 文档进行语义切分，并保留章节标题作为上下文，提高检索准确性。
- **高效向量化**: 集成 Google `gemini-embedding-exp-03-07` 模型生成高质量文本嵌入 (Embeddings)。
- **本地向量存储**: 使用 ChromaDB 进行本地持久化存储，无需额外部署复杂的数据库服务。
- **精准检索问答**: 结合语义检索与 `gemini-2.5-flash` 模型，基于私有数据生成准确、连贯的回答。

## 🛠️ 技术栈

- **LLM**: Google Gemini (`gemini-2.5-flash`)
- **Embedding**: Google Gemini Embedding (`gemini-embedding-exp-03-07`)
- **Vector DB**: ChromaDB
- **Text Processing**: LangChain (`RecursiveCharacterTextSplitter`)
- **Language**: Python 3.10+

## 🚀 快速开始

### 1. 克隆仓库

```bash
git clone <your-repo-url>
cd RAG_project
```

### 2. 环境准备

建议使用 Python 虚拟环境来管理依赖：

```bash
# 创建虚拟环境
python -m venv .venv

# 激活虚拟环境 (Windows)
.venv\Scripts\activate

# 激活虚拟环境 (Linux/Mac)
source .venv/bin/activate
```

### 3. 安装依赖

```bash
pip install -r requirements.txt
```

### 4. 配置环境变量

本项目需要 Google Gemini API Key 才能运行。
请确保在系统环境变量中设置 `GEMINI_API_KEY`。

**Windows PowerShell:**
```powershell
$env:GEMINI_API_KEY="你的_API_KEY"
```

**Linux/Mac:**
```bash
export GEMINI_API_KEY="你的_API_KEY"
```

或者在代码中通过 `os.environ` 设置（不推荐用于生产环境）。

## 📖 使用指南

### 1. 准备数据
将你的 Markdown 格式知识库文件放置在 `static/` 目录下。默认读取 `static/source1.md`。

### 2. 核心模块说明

- **`chunk.py`**: 负责读取 Markdown 文件，并按章节和字符数限制进行切分。
- **`embed.py`**: 包含嵌入生成、数据库构建 (`create_db`)、检索 (`query_db`) 和最终问答生成的逻辑。

### 3. 运行项目

你可以直接运行 `embed.py` 来测试完整的 RAG 流程：

```bash
python embed.py
```

**注意**: 
- 首次运行时，你需要建立向量数据库。请确保 `embed.py` 中的 `create_db()` 函数调用被执行（取消注释）。
- 数据库建立后，数据会持久化保存在 `./chroma.db` 目录中。后续运行时可以直接进行检索，无需重复建库。

## 📂 项目结构

```
RAG_project/
├── chunk.py            # 文档切分模块 (LangChain集成)
├── embed.py            # 核心主程序：嵌入、存储、检索、生成
├── Ipynb_importer.py   # Jupyter Notebook 导入辅助工具
├── requirements.txt    # 项目依赖列表
├── static/             # 数据源目录
│   └── source1.md      # 示例文档
├── chroma.db/          # 向量数据库持久化目录 (自动生成)
└── README.md           # 项目说明文档
```

## ⚠️ 注意事项

- 请确保你的网络环境可以访问 Google Gemini API。
- `chroma.db` 文件夹包含生成的向量数据，通常不需要提交到 Git 仓库（建议加入 `.gitignore`）。
- 如果遇到 `ModuleNotFoundError`，请检查是否正确激活了虚拟环境并安装了所有依赖。

## 📄 许可证

[MIT License](LICENSE)
