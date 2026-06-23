from flask import Flask, render_template_string, request, jsonify

app = Flask(__name__)

message = "No message yet"

HTML = """
<!DOCTYPE html>
<html>
<head>
    <title>LAN Broadcast</title>
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <style>
        body {
            font-family: Arial, sans-serif;
            background: #111;
            color: white;
            text-align: center;
            padding: 30px;
        }
        .box {
            background: #222;
            padding: 25px;
            border-radius: 12px;
            display: inline-block;
            width: 90%;
            max-width: 600px;
            box-shadow: 0 0 12px rgba(255,255,255,0.08);
        }
        h1 {
            color: #00d4ff;
            margin-bottom: 20px;
        }
        #msg {
            font-size: 24px;
            margin: 20px 0;
            color: #00ff99;
            min-height: 40px;
            word-wrap: break-word;
        }
        input[type="text"] {
            width: 80%;
            max-width: 400px;
            padding: 12px;
            border-radius: 8px;
            border: none;
            outline: none;
            font-size: 16px;
            margin-top: 10px;
        }
        button {
            padding: 12px 20px;
            margin-left: 10px;
            border: none;
            border-radius: 8px;
            background: #00d4ff;
            color: black;
            font-weight: bold;
            cursor: pointer;
            font-size: 16px;
        }
        button:hover {
            background: #00b8dd;
        }
        .small {
            margin-top: 15px;
            color: #aaa;
            font-size: 14px;
        }
    </style>
</head>
<body>
    <div class="box">
        <h1>LAN Broadcast Channel</h1>

        <div id="msg">Loading message...</div>

        <input type="text" id="messageInput" placeholder="Type message here">
        <button onclick="sendMessage()">Send</button>

        <div class="small">
            Open this page on your phone too. Whatever you send from laptop will appear there.
        </div>
    </div>

    <script>
        async function fetchMessage() {
            try {
                let res = await fetch('/get_message');
                let data = await res.json();
                document.getElementById('msg').innerText = data.message;
            } catch (e) {
                document.getElementById('msg').innerText = "Connection lost";
            }
        }

        async function sendMessage() {
            let msg = document.getElementById("messageInput").value.trim();

            if (msg === "") {
                alert("Please enter a message");
                return;
            }

            let formData = new FormData();
            formData.append("message", msg);

            await fetch('/send', {
                method: 'POST',
                body: formData
            });

            document.getElementById("messageInput").value = "";
            fetchMessage();
        }

        // allow Enter key to send message
        document.addEventListener("DOMContentLoaded", function() {
            document.getElementById("messageInput").addEventListener("keypress", function(event) {
                if (event.key === "Enter") {
                    sendMessage();
                }
            });
        });

        fetchMessage();
        setInterval(fetchMessage, 1000);
    </script>
</body>
</html>
"""

@app.route("/")
def home():
    return render_template_string(HTML)

@app.route("/get_message")
def get_message():
    global message
    return jsonify({"message": message})

@app.route("/send", methods=["POST"])
def send():
    global message
    message = request.form.get("message", "")
    return "Message updated!"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)