# Multi-Page Web Server Using Python Sockets

A complete socket-based web server implementation that handles multiple pages, serves static files, and supports concurrent connections using threading - all without any web frameworks!

## 🎯 Features Implemented

### ✅ Task 1: Multi-Page Support
- **Home Page** (`/` or `/index`) - Welcome page with navigation
- **About Page** (`/about`) - Information about the project
- **Media Page** (`/media`) - Multimedia content showcase
- **404 Page** - Custom error page for non-existent routes

### ✅ Task 2: HTML Content Enhancement
All pages include:
- Semantic HTML5 structure
- Multiple `<h1>` and `<p>` tags
- Navigation bar for easy page switching
- CSS styling for better presentation

### ✅ Task 3: Multimedia Support
The `/media` page displays:
- **Image** - JPEG/PNG images with proper rendering
- **Audio** - MP3 audio player with controls
- **Video** - MP4 video player with controls
- **External Media** - Demonstration using external URLs

### ✅ Task 4: Serving Static Files
The server can serve static files from the `/static/` directory:
- Images (`.jpg`, `.png`, `.gif`)
- Audio files (`.mp3`)
- Video files (`.mp4`)
- Proper `Content-Type` headers for each file type
- Binary file handling for media content

### ✅ Task 5: Multiple Client Handling
- Uses Python's `threading` module
- Each client connection handled in a separate thread
- Server remains responsive under concurrent load
- Daemon threads for automatic cleanup

## 🚀 How to Run

### Prerequisites
- Python 3.6 or higher
- No external dependencies required for basic functionality

### Starting the Server

1. **Navigate to the project directory:**
   ```bash
   cd "d:\Visual Studio Code\Projects\Web Server"
   ```

2. **Run the server:**
   ```bash
   python websvr.py
   ```

3. **Open your browser and visit:**
   - Home: http://localhost:8080/
   - About: http://localhost:8080/about
   - Media: http://localhost:8080/media

### Stopping the Server
Press `Ctrl+C` in the terminal to stop the server.

## 📁 Project Structure

```
Web Server/
│
├── websvr.py              # Main web server implementation
├── generate_media.py      # Script to generate sample media files
├── README.md             # This file
│
└── static/               # Static files directory
    ├── README.txt       # Instructions for adding media files
    ├── sample.jpg       # Sample image (generated)
    ├── sample.mp3       # Sample audio (optional)
    └── sample.mp4       # Sample video (optional)
```

## 🎨 Generating Sample Media Files

To create sample media files for the `/media` page:

```bash
python generate_media.py
```

This will attempt to create sample files. If the required libraries (PIL, NumPy, OpenCV) are not installed, it will create minimal placeholders.

**Alternative:** Simply add your own media files to the `static/` directory:
- `sample.jpg` - Any JPEG or PNG image
- `sample.mp3` - Any MP3 audio file  
- `sample.mp4` - Any MP4 video file

## 🔧 Technical Implementation

### HTTP Request Parsing
- Extracts method and path from HTTP request line
- Routes requests to appropriate handlers
- Parses URL paths for file serving

### Content-Type Detection
Automatic detection based on file extension:
- `text/html` for HTML pages
- `image/jpeg`, `image/png` for images
- `audio/mpeg` for MP3 files
- `video/mp4` for MP4 files

### Response Headers
Proper HTTP/1.1 responses with:
- Status codes (200 OK, 404 Not Found)
- Content-Type headers
- Content-Length headers
- Connection: close for HTTP/1.0 compatibility

### Threading Model
- Main thread accepts connections
- Each client handled in a separate daemon thread
- Graceful shutdown with keyboard interrupt handling

## 🧪 Testing the Server

### Test Multiple Pages
```bash
# In browser, visit:
http://localhost:8080/          # Home page
http://localhost:8080/about     # About page
http://localhost:8080/media     # Media page
http://localhost:8080/xyz       # Should show 404
```

### Test Static File Serving
Add files to `static/` directory and access them:
```bash
http://localhost:8080/static/sample.jpg
http://localhost:8080/static/sample.mp3
```

### Test Concurrent Connections
Open multiple browser tabs simultaneously - the server should handle all requests without crashing.

## 📝 Key Code Components

### Main Functions

1. **`get_content_type(file_path)`** - Determines MIME type from file extension
2. **`get_home_page()`** - Returns HTML for home page
3. **`get_about_page()`** - Returns HTML for about page
4. **`get_media_page()`** - Returns HTML for media page with multimedia elements
5. **`get_404_page()`** - Returns HTML for 404 error page
6. **`handle_client(client_socket, client_address)`** - Processes individual client requests
7. **`main()`** - Initializes server socket and accepts connections

### Request Routing Logic

```python
if path == '/' or path == '/index':
    # Serve home page
elif path == '/about':
    # Serve about page
elif path == '/media':
    # Serve media page
elif path.startswith('/static/'):
    # Serve static file
else:
    # Return 404
```

## 🎓 Learning Outcomes

This project demonstrates:

1. **Low-level networking** - Understanding TCP sockets
2. **HTTP protocol** - Request/response structure
3. **File I/O** - Reading binary and text files
4. **Threading** - Concurrent request handling
5. **Content negotiation** - MIME types and headers
6. **Error handling** - Proper exception management
7. **Web fundamentals** - How web servers actually work

## ⚠️ Limitations

This is an educational server with some limitations:

- No HTTPS support (only HTTP)
- No request body parsing (POST data)
- No session management or cookies
- No caching mechanisms
- No compression (gzip)
- Single-threaded file operations
- Limited error handling for malformed requests
- No support for HTTP/2 or HTTP/3

## 🔒 Security Notice

**This server is for educational purposes only!**

Do NOT use this in production. It lacks essential security features:
- No input validation/sanitization
- No directory traversal protection
- No rate limiting
- No authentication
- No request size limits

## 📚 Requirements Met

### Technical Constraints
- ✅ Uses only Python's `socket` module (no Flask, Django, FastAPI)
- ✅ No `http.server` module
- ✅ Runs on localhost
- ✅ Compatible with modern browsers

### Assignment Tasks
- ✅ Multi-page support (/, /about, /media)
- ✅ HTML content enhancement (h1, p tags)
- ✅ Multimedia support (image, audio, video)
- ✅ Static file serving with correct Content-Types
- ✅ Multiple client handling with threading

## 🎉 Success Criteria

The server successfully:
1. ✅ Serves multiple distinct pages
2. ✅ Displays multimedia content
3. ✅ Handles concurrent connections
4. ✅ Serves static files correctly
5. ✅ Uses only raw sockets
6. ✅ Works in standard web browsers

## 📖 Additional Resources

- [Python Socket Documentation](https://docs.python.org/3/library/socket.html)
- [HTTP/1.1 RFC 2616](https://tools.ietf.org/html/rfc2616)
- [MIME Types](https://developer.mozilla.org/en-US/docs/Web/HTTP/Basics_of_HTTP/MIME_types)
- [Python Threading](https://docs.python.org/3/library/threading.html)

## 👨‍💻 Author

Created for the Multi-Page Web Server assignment using Python sockets.

---

**Happy Socket Programming! 🚀**
