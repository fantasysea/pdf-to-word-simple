# pdf-to-word-simple

一个尽量“简单可用”的 PDF 转 Word（.docx）技能/脚本：从 PDF 中按页提取文本并写入可编辑的 Word 文档。

注意：这是 **best-effort 文本提取**，不做 OCR；如果 PDF 是扫描件/图片型 PDF，输出可能几乎为空。

## 功能

- PDF -> DOCX：逐页提取文本，按行写入段落
- 自动分页：PDF 每页对应 Word 的分页符
- 适合场景：需要把“文字型 PDF”变成可复制编辑的 Word

## 限制

- 不保证版式：表格、多栏、复杂排版可能错位
- 不支持 OCR：扫描件/图片型 PDF 基本提取不到文字

## 安装

### 1) 获取代码

```bash
git clone https://github.com/fantasysea/pdf-to-word-simple.git
cd pdf-to-word-simple
```

### 2) 安装依赖（Python 3）

推荐用虚拟环境：

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -U pip
pip install -r requirements.txt
```

如果你不想用 requirements 文件，也可以直接安装：

```bash
pip install pypdf python-docx
```

## 使用

### 作为命令行脚本使用

```bash
python scripts/convert_pdf_to_docx.py "input.pdf" --out "output.docx" --overwrite
```

- 不传 `--out` 时，默认输出到同目录同名 `.docx`
- 输出已存在时，必须显式加 `--overwrite`

### 作为 Skill 使用（OpenCode/OhMyOpenCode 体系）

该目录包含 `SKILL.md`，用于被技能系统识别。

典型使用方式：

1. 把整个文件夹放到你的 skills 目录中（例如：`myskills/pdf-to-word-simple/`）。
2. 在对话中提供 PDF 文件（上传或给出本机路径），并提出类似请求：

   - “把这个 PDF 转成 Word（docx）”
   - “PDF to Word: /path/to/file.pdf”

技能会调用内部脚本完成转换，并返回生成的 `.docx` 文件。

## 开发者说明

- 核心脚本：`scripts/convert_pdf_to_docx.py`
- Skill 定义：`SKILL.md`
