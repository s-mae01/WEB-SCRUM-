import os

from fastapi import FastAPI
from fastapi.responses import Response
from sqlalchemy import create_engine, text
from weasyprint import HTML

app = FastAPI(title="販売管理API")
engine = create_engine(os.environ["DATABASE_URL"], pool_pre_ping=True)


@app.get("/api/health")
def health():
    with engine.connect() as conn:
        version = conn.execute(text("SELECT VERSION()")).scalar()
    return {"status": "ok!", "mysql": version}


@app.get("/api/test-pdf")
def test_pdf():  # PDF生成は重いので async にしない
    html = """
    <html><head><meta charset="utf-8">
    <style>
      @page { size: A4; margin: 20mm; }
      body { font-family: 'Noto Sans CJK JP'; }
    </style></head>
    <body>
      <h1>御見積書</h1>
      <p>日本語帳票の出力テストです。合計金額 ¥1,234,567（税込）</p>
    </body></html>
    """
    pdf = HTML(string=html).write_pdf()
    return Response(pdf, media_type="application/pdf")
