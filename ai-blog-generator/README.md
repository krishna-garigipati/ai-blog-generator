# AI Blog Generator

An AI-powered Blog Generator that creates complete blog articles based on a given topic or keywords.

## Project Overview

This project focuses on building an AI-powered Blog Generator that creates complete blog articles based on a given topic or keywords. Users can input a blog topic or keywords, generate full-length blog content, and customize tone and length.

## Features

- Input blog topic or keywords
- Select tone (informative, casual, professional)
- Select content length (short, medium, long)
- Generate full blog content (title, introduction, body, conclusion)
- Structured output with headings
- Display blog content
- Option to copy/download generated content

## Tech Stack

- **Frontend**: HTML, CSS, JavaScript
- **Backend**: Python (Flask)
- **AI Integration**: Groq API (Mixtral model)
- **Environment**: Python-dotenv for environment variable management

## Project Structure

```
ai-blog-generator/
│
├── frontend/
│ ├── index.html
│ ├── css/style.css
│ └── js/script.js
│
├── backend/
│ ├── app.py
│ ├── routes.py
│ └── utils.py
│
├── .env
├── requirements.txt
└── README.md
```

## Setup Instructions

1. Clone the repository
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Set your Groq API key in the `.env` file:
   ```
   GROQ_API_KEY=your_groq_api_key_here
   ```
4. Run the backend:
   ```bash
   python backend/app.py
   ```
5. Open `frontend/index.html` in your browser

## Usage

1. Enter a blog topic or keywords in the input field
2. Select the desired tone (informative, casual, professional)
3. Select the content length (short, medium, long)
4. Click "Generate Blog"
5. Wait for the AI to generate your blog content
6. Use the buttons to copy or download the generated blog

## API Integration

This project uses the Groq API with the Mixtral model for AI-powered content generation. The API key is securely stored in the `.env` file and loaded using python-dotenv.

## Customization

You can customize the blog generation by modifying the prompt in `backend/utils.py`. The current prompt includes specifications for tone, length, and structure to ensure high-quality, well-formatted output.

## Notes

- This is a training project focused on understanding long-form text generation and prompt engineering
- The focus is on structured content generation with proper headings and flow
- Error handling is implemented for API requests and responses
- The UI is kept simple and intuitive for ease of use

## Future Enhancements

- SEO optimization (keywords, meta description)
- Add image suggestions
- Save blog drafts
- Multi-language support
- Advanced formatting options