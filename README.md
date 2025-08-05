# 🚀 LangExtract Demo Tutorials

> **Professional tutorials showcasing Google's LangExtract library for intelligent entity extraction**

[![Python](https://img.shields.io/badge/Python-3.8%2B-blue?style=flat-square&logo=python)](https://www.python.org/)
[![Google AI](https://img.shields.io/badge/Google%20AI-Gemini%202.5-orange?style=flat-square)](https://ai.google.dev/)
[![LangExtract](https://img.shields.io/badge/LangExtract-Google-green?style=flat-square)](https://github.com/google/langextract)
[![Tutorials](https://img.shields.io/badge/Tutorials-Interactive-purple?style=flat-square)]()

## 🎯 Overview

A comprehensive collection of **hands-on tutorials** demonstrating advanced entity extraction using Google's LangExtract library. Features real-world examples, interactive visualizations, and production-ready code patterns for AI-powered text analysis.

## 🎬 Live Demo

![LangExtract Demo](https://github.com/user-attachments/assets/7285fb6d-4086-4529-b26b-78d747de4106)

Image: <img width="861" height="592" alt="Screenshot (149)" src="https://github.com/user-attachments/assets/b133836a-6d9f-41fe-951d-3ee3a49f5c57" />

*Interactive entity extraction with real-time visualization*

### ✨ Key Features

- **🎓 Educational Tutorials** - Step-by-step learning with practical examples
- **🧠 Smart Entity Recognition** - People, organizations, dates, locations, financial terms
- **📊 Interactive Visualizations** - HTML-based entity highlighting with animations
- **⚡ Google Gemini Integration** - Powered by cutting-edge language models
- **🎯 Real-world Examples** - Sports, healthcare, business use cases
- **🔧 Production Patterns** - Error handling, environment management, best practices

## 🏗️ Architecture

```mermaid
graph LR
    A[📄 Input Text] --> B[🤖 Gemini AI]
    B --> C[🎯 Entity Extraction]
    C --> D[📊 Interactive Viz]
    
    E[📋 Examples] --> B
    F[🔧 Prompts] --> B
    
    style A fill:#e1f5fe
    style D fill:#e8f5e8
    style B fill:#fff3e0
```

## 🛠️ Technical Stack

- **🤖 Google LangExtract** - Advanced entity extraction framework
- **⚡ Gemini 2.5 Flash** - State-of-the-art language model
- **📊 Interactive HTML** - Custom visualization with animations
- **🐍 Python Ecosystem** - Modern development practices

## 🚀 Quick Start

### Prerequisites
- Python 3.8+
- Google AI Studio API Key

### Installation

```bash
# Clone repository
git clone https://github.com/Bayzid03/langextract-demo.git
cd langextract-demo

# Install LangExtract
pip install git+https://github.com/google/langextract

# Configure API key
echo "GOOGLE_API_KEY=your_google_api_key" > .env

# Run basic tutorial
python basic_example.py
```

### Example Usage

```python
import langextract as lx

# Extract entities with examples
result = lx.extract(
    text_or_documents="Neymar Jr. signed with Santos FC...",
    prompt_description="Extract people, organizations, dates...",
    examples=[...],  # Few-shot learning examples
    api_key=api_key,
    model_id="gemini-2.5-flash"
)

# Generate interactive visualization
html_viz = lx.visualize("results.jsonl")
```

## 📚 Tutorial Collection

### **🏈 Basic Sports Entity Extraction**
- **File**: `basic_example.py`
- **Focus**: People, organizations, dates, financial terms
- **Features**: Interactive HTML visualization, error handling
- **Use Case**: Sports news analysis and contract tracking

### **🔬 Advanced Healthcare Example** *(Coming Soon)*
- Medical entity recognition with specialized terminology
- Drug interactions and dosage extraction
- Clinical trial data processing

### **💼 Business Document Analysis** *(Coming Soon)*
- Contract clause identification
- Financial statement parsing
- Legal entity extraction

## 🎨 Interactive Features

### **Real-time Visualization**
- **🎯 Entity Highlighting** - Color-coded text spans with tooltips
- **⏯️ Animation Controls** - Play/pause entity discovery sequence
- **📊 Progress Tracking** - Visual progress bar and entity counters
- **🔍 Detail View** - Character positions and extraction metadata

### **Tutorial Benefits**
- **📖 Self-paced Learning** - Clear code structure with detailed comments
- **🎯 Practical Examples** - Real-world text processing scenarios
- **🛠️ Best Practices** - Error handling, API management, optimization
- **📊 Visual Feedback** - Immediate results with interactive displays

## 📁 Project Structure

```
langextract-demo/
├── basic_example.py              # Sports entity extraction tutorial
├── basic_extraction_viz.html     # Generated interactive visualization
├── .env                         # API configuration
├── requirements.txt             # Dependencies (coming soon)
└── demo/                       # Demo assets
    └── langextract-demo.gif    # Tutorial demonstration
```

## 🎯 Learning Outcomes

**After completing these tutorials, you'll master:**

- **🧠 Entity Extraction Patterns** - Design effective prompts and examples
- **⚡ API Integration** - Google AI services with proper error handling  
- **📊 Data Visualization** - Create engaging interactive displays
- **🔧 Production Deployment** - Environment management and optimization
- **🎓 Few-shot Learning** - Leverage examples for better accuracy

## 🌟 Advanced Techniques

### **Few-shot Learning**
```python
# Use domain-specific examples for better accuracy
examples = [lx.data.ExampleData(text="...", extractions=[...])]
```

### **Custom Visualization**
- **Animated highlighting** with smooth transitions
- **Responsive design** for mobile and desktop
- **Export functionality** for presentations and reports

## 🎯 Use Cases

- **📊 Business Intelligence** - Automated document analysis
- **🏥 Healthcare** - Medical record processing  
- **⚖️ Legal Tech** - Contract and compliance review
- **📰 Media Analysis** - News and social media monitoring
- **🎓 Education** - Learning AI/NLP concepts interactively

## 🚀 Future Tutorials

- [ ] **Multi-language Support** - Entity extraction in Spanish, French, German
- [ ] **Custom Model Fine-tuning** - Domain-specific entity recognition
- [ ] **Batch Processing** - Large-scale document analysis
- [ ] **API Integration Patterns** - Production deployment strategies

## 🤝 Contributing

Contributions welcome! Areas of focus:
- **📚 New Tutorial Topics** - Additional domain examples
- **🎨 Visualization Enhancements** - Advanced interactive features
- **🔧 Code Optimization** - Performance improvements
- **📖 Documentation** - Clearer explanations and examples

## 📄 License

MIT License - See [LICENSE](LICENSE) for details.

---

**Learn AI entity extraction through practical, interactive tutorials** 🎓✨
