document.getElementById('blogForm').addEventListener('submit', async function(e) {
    e.preventDefault();
    
    const topic = document.getElementById('topic').value;
    const tone = document.getElementById('tone').value;
    const length = document.getElementById('length').value;
    
    // Show loading state
    const submitButton = this.querySelector('button[type="submit"]');
    const originalText = submitButton.textContent;
    submitButton.textContent = 'Generating...';
    submitButton.disabled = true;
    
    try {
        const response = await fetch('http://localhost:5000/generate', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({ topic, tone, length })
        });
        
        if (!response.ok) {
            throw new Error(`HTTP error! status: ${response.status}`);
        }
        
        const data = await response.json();
        if (data.error) {
            throw new Error(data.error);
        }
        
        displayBlog(data.blog);
    } catch (error) {
        displayError(error.message);
    } finally {
        submitButton.textContent = originalText;
        submitButton.disabled = false;
    }
});

function displayBlog(content) {
    const blogContentDiv = document.getElementById('blogContent');
    blogContentDiv.textContent = content;
    document.getElementById('result').style.display = 'block';
}

function displayError(message) {
    const blogContentDiv = document.getElementById('blogContent');
    blogContentDiv.textContent = `Error: ${message}`;
    document.getElementById('result').style.display = 'block';
}

// Copy to clipboard functionality
document.getElementById('copyBtn').addEventListener('click', function() {
    const blogContent = document.getElementById('blogContent').textContent;
    navigator.clipboard.writeText(blogContent).then(() => {
        alert('Blog copied to clipboard!');
    }).catch(err => {
        alert('Failed to copy: ' + err);
    });
});

// Download as TXT functionality
document.getElementById('downloadBtn').addEventListener('click', function() {
    const blogContent = document.getElementById('blogContent').textContent;
    const blob = new Blob([blogContent], { type: 'text/plain' });
    const url = URL.createObjectURL(blob);
    
    const a = document.createElement('a');
    a.href = url;
    a.download = 'blog.txt';
    document.body.appendChild(a);
    a.click();
    document.body.removeChild(a);
    URL.revokeObjectURL(url);
});