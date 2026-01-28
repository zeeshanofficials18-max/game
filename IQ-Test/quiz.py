# streamlit_app.py
# Streamlit app that runs the EXACT provided HTML with no changes

import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(page_title="Molten Onyx", layout="wide")

HTML_CODE = r"""
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Molten Onyx Registration</title>
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link href="https://fonts.googleapis.com/css2?family=Inter:wght@300;500;800&family=JetBrains+Mono:wght@300&display=swap" rel="stylesheet">
    <style>
        :root {
            --bg: #030303;
            --onyx: #0a0a0b;
            --surface: rgba(15, 15, 18, 0.7);
            --accent: #6366f1;
            --accent-glow: rgba(99, 102, 241, 0.3);
            --text-main: #f4f4f5;
            --text-dim: #71717a;
            --viscosity-ease: cubic-bezier(0.2, 0.8, 0.2, 1);
        }

        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
            -webkit-font-smoothing: antialiased;
        }

        body {
            background-color: var(--bg);
            color: var(--text-main);
            font-family: 'Inter', sans-serif;
            height: 100vh;
            display: flex;
            align-items: center;
            justify-content: center;
            overflow: hidden;
        }

        .viscosity-bg {
            position: fixed;
            top: 0;
            left: 0;
            width: 100%;
            height: 100%;
            z-index: -1;
            background: radial-gradient(circle at 50% 50%, #0d0d12 0%, #030303 100%);
        }

        .blob {
            position: absolute;
            width: 500px;
            height: 500px;
            background: linear-gradient(135deg, #1e1b4b 0%, #312e81 100%);
            filter: blur(80px);
            border-radius: 50%;
            opacity: 0.4;
            animation: move 25s infinite alternate var(--viscosity-ease);
        }

        .blob-2 {
            bottom: -10%;
            right: -10%;
            width: 600px;
            height: 600px;
            background: linear-gradient(135deg, #4338ca 0%, #1e1b4b 100%);
            opacity: 0.2;
            animation: move 30s infinite alternate-reverse var(--viscosity-ease);
        }

        @keyframes move {
            from { transform: translate(-10%, -10%) scale(1); }
            to { transform: translate(10%, 10%) scale(1.2); }
        }

        .onyx-card {
            position: relative;
            width: 100%;
            max-width: 440px;
            padding: 3rem;
            background: var(--surface);
            backdrop-filter: blur(24px) saturate(180%);
            -webkit-backdrop-filter: blur(24px) saturate(180%);
            border-radius: 40px;
            border: 1px solid rgba(255, 255, 255, 0.06);
            box-shadow: 
                0 30px 60px -12px rgba(0, 0, 0, 0.5),
                0 0 0 1px rgba(255, 255, 255, 0.03),
                inset 0 1px 1px rgba(255, 255, 255, 0.05);
            animation: card-reveal 1.2s var(--viscosity-ease);
        }

        @keyframes card-reveal {
            from { opacity: 0; transform: translateY(30px) scale(0.98); }
            to { opacity: 1; transform: translateY(0) scale(1); }
        }

        .header { margin-bottom: 2.5rem; }

        .header h1 {
            font-size: 2rem;
            font-weight: 800;
            letter-spacing: -0.04em;
            margin-bottom: 0.5rem;
            background: linear-gradient(to bottom, #fff, #a1a1aa);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
        }

        .header p {
            font-family: 'JetBrains Mono', monospace;
            font-size: 0.75rem;
            color: var(--text-dim);
            text-transform: uppercase;
            letter-spacing: 0.1em;
        }

        .input-wrapper { margin-bottom: 1.5rem; }

        .input-wrapper label {
            display: block;
            font-size: 0.7rem;
            font-weight: 600;
            color: var(--text-dim);
            margin-bottom: 0.5rem;
            margin-left: 1rem;
            text-transform: uppercase;
            letter-spacing: 0.05em;
        }

        .input-field {
            width: 100%;
            padding: 1.1rem 1.5rem;
            background: rgba(0, 0, 0, 0.3);
            border: 1px solid rgba(255, 255, 255, 0.05);
            border-radius: 20px;
            color: var(--text-main);
            font-family: 'Inter', sans-serif;
            font-size: 0.95rem;
            transition: all 0.4s var(--viscosity-ease);
            outline: none;
        }

        .input-field:focus {
            background: rgba(0, 0, 0, 0.5);
            border-color: var(--accent);
            box-shadow: 0 0 20px var(--accent-glow);
            transform: translateY(-2px);
        }

        .forge-btn {
            width: 100%;
            padding: 1.1rem;
            margin-top: 1rem;
            background: #fff;
            color: #000;
            border: none;
            border-radius: 20px;
            font-weight: 700;
            font-size: 1rem;
            cursor: pointer;
            position: relative;
            overflow: hidden;
            transition: all 0.5s var(--viscosity-ease);
            box-shadow: 0 10px 30px rgba(255, 255, 255, 0.1);
        }

        .forge-btn:hover {
            transform: translateY(-3px);
            box-shadow: 0 15px 40px rgba(99, 102, 241, 0.4);
            background: var(--accent);
            color: white;
        }

        .footer-links { margin-top: 2rem; text-align: center; }

        .footer-links a {
            color: var(--text-dim);
            text-decoration: none;
            font-size: 0.85rem;
        }

        .onyx-card::before {
            content: '';
            position: absolute;
            inset: -1px;
            border-radius: 40px;
            background: linear-gradient(135deg, rgba(255,255,255,0.1), transparent);
            z-index: -1;
        }
    </style>
</head>
<body>

<div class="viscosity-bg">
    <div class="blob"></div>
    <div class="blob blob-2"></div>
</div>

<div class="onyx-card">
    <div class="header">
        <p>Initiate Protocol</p>
        <h1>New Entity</h1>
    </div>

    <form>
        <div class="input-wrapper">
            <label>Identity</label>
            <input type="text" class="input-field" placeholder="Username" required>
        </div>

        <div class="input-wrapper">
            <label>Ether Address</label>
            <input type="email" class="input-field" placeholder="email@onyx.void" required>
        </div>

        <div class="input-wrapper">
            <label>Cipher Key</label>
            <input type="password" class="input-field" placeholder="••••••••" required>
        </div>

        <button class="forge-btn">Register</button>
    </form>

    <div class="footer-links">
        <a href="#">EXISTING_USER?</a>
    </div>
</div>

<script>
const card = document.querySelector('.onyx-card');
document.addEventListener('mousemove', (e) => {
    const xAxis = (window.innerWidth / 2 - e.pageX) / 45;
    const yAxis = (window.innerHeight / 2 - e.pageY) / 45;
    card.style.transform = `rotateY(${xAxis}deg) rotateX(${yAxis}deg)`;
});
</script>

</body>
</html>
"""

components.html(HTML_CODE, height=900, scrolling=False)
