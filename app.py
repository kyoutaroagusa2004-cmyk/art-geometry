import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(page_title="幾何学模様ジェネレーター", layout="wide")
st.title("幾何学模様を自動で描くツール")

# 先ほど作成したHTML/JavaScriptのコードをここに貼り付けます
html_code = """
<!DOCTYPE html>
<html>
<head>
    <style>
        body { font-family: sans-serif; background: #f0f2f5; display: flex; flex-direction: column; align-items: center; padding: 20px; }
        .container { background: white; padding: 20px; border-radius: 8px; box-shadow: 0 2px 10px rgba(0,0,0,0.1); margin-bottom: 20px; }
        table { border-collapse: collapse; margin-bottom: 15px; }
        th { font-size: 14px; color: #333; padding: 10px; }
        input { width: 80px; padding: 5px; border: 1px solid #ccc; border-radius: 4px; }
        button { width: 100%; padding: 10px; background: #add8e6; border: none; border-radius: 4px; cursor: pointer; font-weight: bold; }
        canvas { background: black; border-radius: 8px; }
    </style>
</head>
<body>
<div class="container">
    <table id="configTable">
        <tr><th>模様の名前</th><th>回転角度</th><th>ループ回数</th><th>線の太さ</th></tr>
    </table>
    <button onclick="startDrawing()">リストの順に描画を開始</button>
</div>
<canvas id="turtleCanvas" width="600" height="600"></canvas>
<script>
const defaultData = [["スター", "145", "300", "1.5"], ["スクエア", "91", "250", "1.0"], ["ヘキサ", "61", "200", "2.0"], ["", "", "", ""], ["", "", "", ""]];
const table = document.getElementById('configTable');
for (let i = 0; i < 5; i++) {
    let row = table.insertRow();
    for (let j = 0; j < 4; j++) {
        let cell = row.insertCell();
        let input = document.createElement('input');
        input.value = defaultData[i][j];
        cell.appendChild(input);
    }
}
async function startDrawing() {
    const canvas = document.getElementById('turtleCanvas');
    const ctx = canvas.getContext('2d');
    const rows = table.getElementsByTagName('tr');
    let tasks = [];
    for (let i = 1; i < rows.length; i++) {
        let inputs = rows[i].getElementsByTagName('input');
        if (inputs[1].value && inputs[2].value) {
            tasks.push({angle: parseFloat(inputs[1].value), loop: parseInt(inputs[2].value), weight: parseFloat(inputs[3].value)});
        }
    }
    for (const task of tasks) {
        ctx.fillStyle = "black";
        ctx.fillRect(0, 0, canvas.width, canvas.height);
        let x = canvas.width / 2, y = canvas.height / 2, heading = 0;
        for (let i = 0; i < task.loop; i++) {
            ctx.beginPath();
            ctx.moveTo(x, y);
            ctx.strokeStyle = `hsl(${(i / task.loop) * 360}, 100%, 50%)`;
            ctx.lineWidth = (i * task.weight / 100) + 1;
            const distance = i * 0.8;
            x += distance * Math.cos(heading * Math.PI / 180);
            y += distance * Math.sin(heading * Math.PI / 180);
            heading += task.angle;
            ctx.lineTo(x, y);
            ctx.stroke();
            if (i % 20 === 0) await new Promise(r => requestAnimationFrame(r));
        }
        await new Promise(r => setTimeout(r, 1500));
    }
}
</script>
</body>
</html>
"""

# HTMLコンポーネントとして表示
components.html(html_code, height=900, scrolling=True)
