from flask import Flask, request, jsonify, send_file, render_template
from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas
from reportlab.lib import colors
import tempfile, os, math, requests as http_requests

app = Flask(__name__)
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

def fmt(n):
    return "${:,.2f}".format(round(n, 2))

def generate_contract_pdf(data, output_path):
    client_name    = data.get('clientName', '')
    client_address = data.get('clientAddress', '')
    start_date     = data.get('startDate', 'TBD')
    subtotal       = float(data.get('subtotal', 0))
    tax            = float(data.get('tax', 0))
    tax_rate       = float(data.get('taxRate', 8.75))
    total          = float(data.get('total', 0))
    first_inst     = total * 0.70
    second_inst    = total * 0.30
    furn_budget    = total - 5850

    W, H = letter

    c = canvas.Canvas(output_path, pagesize=letter)

    def draw_bg(page_num):
        bg = os.path.join(BASE_DIR, 'static', f'bg_page{page_num}.png')
        c.drawImage(bg, 0, 0, width=W, height=H)

    draw_bg(1)
    c.setFillColor(colors.black)
    c.setFont("Helvetica-Bold", 11)
    c.drawString(98, H - 198, start_date)
    c.drawString(98, H - 243, f"{client_name}  |  {client_address}")
    c.setFont("Helvetica-Bold", 10)
    c.drawString(311, H - 374, f"{client_name}, {client_address}")
    c.drawString(313, H - 477, client_address)
    c.setFont("Helvetica", 10)
    c.drawString(370, H - 691, start_date)
    c.showPage()

    draw_bg(2)
    c.setFillColor(colors.black)
    c.setFont("Helvetica-Bold", 10)
    c.drawString(200, H - 245, fmt(subtotal))
    c.setFont("Helvetica", 10)
    c.drawString(370, H - 245, fmt(tax))
    c.drawString(430, H - 245, f"{tax_rate:.2f}%")
    c.setFont("Helvetica-Bold", 10)
    c.drawString(468, H - 245, fmt(total))
    c.drawString(230, H - 289, fmt(first_inst))
    c.drawString(252, H - 311, fmt(second_inst))
    c.drawString(210, H - 332, fmt(max(furn_budget, 0)))
    c.showPage()

    draw_bg(3)
    c.showPage()

    draw_bg(4)
    c.setFillColor(colors.black)
    c.setFont("Helvetica", 10)
    c.drawString(63, H - 777, f"Client: {client_name}")
    c.showPage()

    c.save()

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/generate-contract', methods=['POST'])
def generate_contract():
    data = request.json
    tmp = tempfile.NamedTemporaryFile(suffix='.pdf', delete=False)
    tmp.close()
    try:
        generate_contract_pdf(data, tmp.name)
        client = data.get('clientName', 'client').replace(' ', '_')
        filename = f"FlipperQueen_Agreement_{client}.pdf"
        return send_file(tmp.name, as_attachment=True,
                         download_name=filename,
                         mimetype='application/pdf')
    except Exception as e:
        return jsonify({'error': str(e)}), 500
    finally:
        try: os.unlink(tmp.name)
        except: pass

@app.route('/sales-tax', methods=['GET'])
def sales_tax():
    zip_code = request.args.get('zip', '')
    if not zip_code or len(zip_code) < 5:
        return jsonify({'error': 'Invalid zip code'}), 400
    api_key = os.environ.get('API_NINJAS_KEY', '')
    try:
        res = http_requests.get(
            f'https://api.api-ninjas.com/v1/salestax?zip_code={zip_code}',
            headers={'X-Api-Key': api_key},
            timeout=10
        )
        data = res.json()
        if isinstance(data, list) and len(data) > 0:
            rate = float(data[0].get('total_rate', 0.0875)) * 100
            return jsonify({'rate': round(rate, 4), 'zip': zip_code})
        return jsonify({'rate': 8.75, 'zip': zip_code, 'fallback': True})
    except Exception as e:
        return jsonify({'rate': 8.75, 'zip': zip_code, 'fallback': True})

@app.route('/ai-proposal', methods=['POST'])
def ai_proposal():
    data = request.json
    prompt = data.get('prompt', '')
    api_key = os.environ.get('ANTHROPIC_API_KEY', '')
    headers = {
        'Content-Type': 'application/json',
        'x-api-key': api_key,
        'anthropic-version': '2023-06-01'
    }
    body = {
        'model': 'claude-sonnet-4-20250514',
        'max_tokens': 1000,
        'messages': [{'role': 'user', 'content': prompt}]
    }
    try:
        res = http_requests.post('https://api.anthropic.com/v1/messages', json=body, headers=headers, timeout=30)
        res.raise_for_status()
        text = ''.join(b.get('text','') for b in res.json().get('content',[]))
        return jsonify({'text': text})
    except Exception as e:
        return jsonify({'text': 'Unable to generate proposal. Please contact Barry directly at 808-722-4031.', 'error': str(e)})

if __name__ == '__main__':
    app.run(debug=True, port=5000)
