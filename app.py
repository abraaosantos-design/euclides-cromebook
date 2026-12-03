from flask import Flask, request, redirect, url_for, render_template_string, send_file, Response
from datetime import datetime, timezone, timedelta
import json, os, base64

app = Flask(__name__)

# ================= EUCLIDES PLAY =================
registros = []
proximo_id_registro = [1]

SERIAL_UNIDADE_1 = [
    ("01.12.0058","Acer","NXJHMAA0015242D7852P00"),("01.12.0001","Lenovo","PF24GVA3"),("01.12.0002","Lenovo","PX003477"),("01.12.0003","Lenovo","PX000155"),("01.12.0004","Lenovo","PF24FZR0"),("01.12.0005","Lenovo","PF24K5ER"),("01.12.0006","Lenovo","PX000909"),("01.12.0008","Lenovo","PX20774"),("01.12.0009","Lenovo","PX001210"),("01.12.0010","Acer","NXHOHAL001909357CA9501"),("01.12.0012","Acer","NXHKPAL0021909F19501"),("01.12.0013","Acer","NXH0HAL00190935E639501"),("01.12.0014","Lenovo","PF255DWQ"),("01.12.0016","Lenovo","P209ZLQ7"),("01.12.0019","Lenovo","P299B2W"),("01.12.0020","Lenovo","PF24K0YM"),("01.12.0021","Lenovo","PF24GAQ3"),("01.12.0022","Lenovo","PF24K4C0"),("01.12.0023","Lenovo","PF2257EZ"),("01.12.0024","Lenovo","PF24HRKH"),("01.12.0025","Lenovo","PF24LB80"),("01.12.0027","Lenovo","P20A4G45"),("01.12.0028","Lenovo","PF25X1J7"),("01.12.0029","Acer","NXHAL001904292AC9501"),("01.12.0030","Acer","NXH0HAL00190428D969501"),("01.12.0031","Acer","NXH0HAL00190428DBA9501"),("01.12.0032","Acer","NXH0HAL00190428D6E9501"),("01.12.0033","Acer","NXH0HAL00192052CDB9501"),("01.12.0034","Lenovo","PF255A0X"),("01.12.0035","Acer","NXH0HAL00192052D2E9501"),("01.12.0036","Lenovo","PX020982"),("01.12.0037","Lenovo","PX021092"),("01.12.0038","Lenovo","PX020770"),("01.12.0039","Lenovo","P2099BV1"),("01.12.0040","Lenovo","PF24GE08"),("01.12.0041","Lenovo","PF24GAR3"),("01.12.0042","Lenovo","PF24HW1P"),("01.12.0043","Lenovo","PF24K31S"),("01.12.0044","Lenovo","PX000015"),("01.12.0045","Acer","NXH0HAL0019205256C9501"),("01.12.0046","Lenovo","PX004368"),("01.12.0047","Lenovo","PX000982"),("01.12.0048","Lenovo","PF24K03T"),("01.12.0049","Lenovo","PF24GE0L"),("01.12.0050","Lenovo","PF24JCTE"),("01.12.0051","Lenovo","PF24K1DG"),("01.12.0052","Acer","NXH0HAL00192052D1F9501"),("01.12.0053","Lenovo","PF24GGBF"),("01.12.0054","Lenovo","PF24HW3N"),("01.12.0055","Lenovo","PX000704"),("01.12.0056","Lenovo","PX008909"),("01.12.0057","Acer","NXJHRAA001525254A82P00"),("01.12.0059","Acer","NXH0HAL001920526619501"),("01.12.0060","Lenovo","PF24K449"),("01.12.0061","Lenovo","PX008652"),("01.12.0062","Lenovo","PF24JJ4S"),("01.12.0063","Acer","NXJHMAA001524306482P00"),("01.12.0064","Lenovo","PF253XQC"),("01.12.0065","Lenovo","PF254FGV"),
]

def cor_status(status):
    if status == "Em uso": return "background:red; color:white;"
    if status == "Devolvido": return "background:green; color:white;"
    if status == "Manutenção": return "background:yellow; color:black;"
    if status == "Não entregou no dia": return "background:purple; color:white;"
    return "background:gray; color:white;"

@app.route('/foto')
def foto():
    candidatos = ['foto.jpg','foto.jpeg','foto.png','foto.webp','foto','logo.jpg','logo.png','euclides.jpg','euclides.png','static/foto.jpg','static/foto.png','static/logo.png']
    for nome in candidatos:
        if os.path.exists(nome):
            return send_file(nome)
    try:
        for nome in os.listdir('.'):
            baixo = nome.lower()
            if baixo.endswith(('.jpg','.jpeg','.png','.webp')) and ('foto' in baixo or 'logo' in baixo or 'euclides' in baixo):
                return send_file(nome)
    except:
        pass
    svg = """<svg xmlns='http://www.w3.org/2000/svg' width='1200' height='800'><rect width='1200' height='800' fill='#111'/><circle cx='600' cy='400' r='260' fill='#00aaff' opacity='0.25'/><text x='50%' y='46%' dominant-baseline='middle' text-anchor='middle' fill='white' font-family='Arial' font-size='90' font-weight='bold'>EUCLIDES</text><text x='50%' y='58%' dominant-baseline='middle' text-anchor='middle' fill='#00aaff' font-family='Arial' font-size='90' font-weight='bold'>PLAY</text></svg>"""
    return Response(svg, mimetype='image/svg+xml')

@app.route("/")
def index():
    hora_atual = datetime.now().hour
    for r in registros:
        if r['status'] == 'Em uso' and hora_atual >= 17:
            r['status'] = 'Não entregou no dia'
    opcoes_serial = "".join([f"<option value='{a} - {c}'>{a} - {c} - {b}</option>" for a,b,c in SERIAL_UNIDADE_1])
    html = f"""
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <style>
    *{{box-sizing:border-box}}
    body{{font-family:Arial; margin:0; min-height:100vh; background:url('/foto') center center / cover no-repeat fixed;}}
    .fundo{{min-height:100vh; background:rgba(0,0,0,0.45); padding:18px;}}
    .box{{background:rgba(255,255,255,0.92); max-width:1000px; margin:auto; padding:20px; border-radius:18px; box-shadow:0 10px 30px rgba(0,0,0,0.35);}}
    h1{{text-align:center; margin:5px 0 15px 0; letter-spacing:1px;}}
    .circulos{{display:flex; flex-wrap:wrap; justify-content:center; gap:18px; margin:20px 0 25px 0;}}
    .circulo{{width:150px; height:150px; border-radius:50%; display:flex; flex-direction:column; align-items:center; justify-content:center; text-align:center; color:white; text-decoration:none; font-weight:bold; padding:14px; font-size:14px; line-height:1.25; box-shadow:0 8px 20px rgba(0,0,0,0.35); border:4px solid rgba(255,255,255,0.85);}}
    .circulo span{{font-size:30px; margin-bottom:6px;}}
    .estoque{{background:#5C2E12;}} .inventario{{background:#111;}} .unidade1{{background:#e11d48;}}
    input,select{{width:100%; padding:10px; margin:5px 0; box-sizing:border-box; border:1px solid #ccc; border-radius:6px; background:white;}}
    button{{padding:8px 14px; border:none; border-radius:6px; cursor:pointer}}
    table{{width:100%; border-collapse:collapse; margin-top:15px; background:white;}}
    th,td{{padding:8px; border-bottom:1px solid #ddd; text-align:center}}
    .badge{{padding:5px 12px; border-radius:20px; font-weight:bold; font-size:13px}}
    </style>
    <div class="fundo"><div class="box">
    <h1>EUCLIDES PLAY</h1>
    <div class="circulos">
      <a class="circulo estoque" href="/estoque"><span>📦</span>BALANÇO DE ESTOQUE - TI</a>
      <a class="circulo inventario" href="/inventario"><span>📋</span>INVENTÁRIO DE NOTEBOOKS</a>
      <a class="circulo unidade1" href="/unidade1"><span>🔢</span>UNIDADE 1 - SERIAIS</a>
    </div>
    <form action="/cadastrar-registro" method="post">
        <select name="unidade" id="unidadeSelect" onchange="atualizarSerial()" required>
            <option value="">Selecione a Unidade</option><option>Colégio Unidade 1</option><option>Creche Vila da Penha Unidade 2</option><option>Vila da Penha Unidade 3</option><option>Cachambi Unidade 4</option><option>Creche Cachambi</option><option>Vila Isabel Unidade 5</option><option>Valqueire Unidade 6</option><option>Valqueire Unidade 7</option>
        </select>
        <input name="nome" placeholder="Nome do aluno" required>
        <input name="turma" placeholder="Turma ex: 901" required>
        <label style="font-size:13px; font-weight:bold;">N do Chromebook / Serial:</label>
        <input name="chromebook" id="chromebookSelect" list="listaSeriais" placeholder="Primeiro selecione a Unidade" required>
        <datalist id="listaSeriais"></datalist>
        <select name="status" id="selectStatus" onchange="pintarSelect()" style="background:red; color:white; font-weight:bold;">
            <option style="background:red; color:white;">Em uso</option><option style="background:green; color:white;">Devolvido</option><option style="background:yellow; color:black;">Manutenção</option>
        </select>
        <button style="background:#00aaff;color:white; width:100%; padding:12px; font-weight:bold;">Cadastrar</button>
    </form>
    <script>
    var opcoesUnidade1 = `{opcoes_serial}`;
    function atualizarSerial(){{
        var u = document.getElementById('unidadeSelect').value;
        var lista = document.getElementById('listaSeriais');
        var campo = document.getElementById('chromebookSelect');
        if(u.includes('Unidade 1')){{
            lista.innerHTML = opcoesUnidade1;
            campo.placeholder = 'Digite ou escolha o serial - Unidade 1';
        }} else if(u == ''){{
            lista.innerHTML = '';
            campo.placeholder = 'Primeiro selecione a Unidade';
        }} else {{
            lista.innerHTML = '';
            campo.placeholder = 'Digite o serial desta unidade';
        }}
    }}
    function pintarSelect(){{ var s=document.getElementById('selectStatus'); if(s.value=='Em uso'){{s.style.background='red'; s.style.color='white';}} if(s.value=='Devolvido'){{s.style.background='green'; s.style.color='white';}} if(s.value=='Manutenção'){{s.style.background='yellow'; s.style.color='black';}} }}
    </script>
    <div style="overflow-x:auto"><table><tr><th>ID</th><th>Unidade</th><th>Aluno</th><th>Turma</th><th>Chromebook / Serial</th><th>Status</th><th>Acao</th></tr>
    """
    for r in registros:
        html += f"<tr><td>{r['id']}</td><td>{r['unidade']}</td><td>{r['nome']}</td><td>{r['turma']}</td><td>{r['chromebook']}</td><td><span class='badge' style='{cor_status(r['status'])}'>{r['status']}</span></td><td><form action='/excluir-registro/{r['id']}' method='post'><button style='background:red;color:white'>Excluir</button></form></td></tr>"
    html += "</table></div></div></div>"
    return render_template_string(html)

@app.route("/cadastrar-registro", methods=["POST"])
def cadastrar_registro():
    registros.append({"id": proximo_id_registro[0], "unidade": request.form['unidade'], "nome": request.form['nome'], "turma": request.form['turma'], "chromebook": request.form['chromebook'], "status": request.form['status']})
    proximo_id_registro[0] += 1
    return redirect(url_for('index'))

@app.route("/excluir-registro/<int:id>", methods=["POST"])
def excluir_registro(id):
    global registros
    registros = [r for r in registros if r['id'] != id]
    return redirect(url_for('index'))

def pagina_seriais(titulo):
    linhas = "".join([f"<tr><td>{a}</td><td>{b}</td><td>{c}</td></tr>" for a,b,c in SERIAL_UNIDADE_1])
    return f"""<html><head><meta charset='utf-8'><meta name='viewport' content='width=device-width, initial-scale=1'><title>{titulo}</title><style>body{{font-family:Arial;background:#0f0f0f;color:#fff;padding:20px}} .box{{background:#1a1a1a;padding:20px;border-radius:12px;max-width:1000px;margin:auto}} input{{width:100%;padding:12px;border-radius:8px;border:1px solid #333;background:#222;color:#fff}} table{{width:100%;border-collapse:collapse;margin-top:10px}} th,td{{padding:10px;border-bottom:1px solid #333;text-align:left}} th{{background:#e11d48}} a{{color:#fff}}</style></head><body><div class='box'><a href='/'>← Voltar</a><h1>{titulo}</h1><p>Total Unidade 1: <b id='total'>59</b> | Outras Unidades: Vazio</p><input id='busca' placeholder='Buscar por patrimônio, serial, marca...'><div style='overflow-x:auto'><table><thead><tr><th>Patrimônio</th><th>Marca</th><th>Serial</th></tr></thead><tbody id='tabela'>{linhas}</tbody></table></div></div><script>const b=document.getElementById('busca'); b.addEventListener('input',()=>{{const q=b.value.toLowerCase(); let n=0; document.querySelectorAll('#tabela tr').forEach(r=>{{const ok=r.innerText.toLowerCase().includes(q); r.style.display=ok?'':'none'; if(ok)n++;}}); document.getElementById('total').textContent=n;}});</script></body></html>"""

@app.route('/inventario')
def inventario(): return pagina_seriais("Inventário - Notebooks - Unidade 1")

@app.route('/unidade1')
def unidade1(): return pagina_seriais("UNIDADE 1 - SERIAL DE TODOS OS CHROMES")

# ================= ESTOQUE =================
ARQUIVO = "estoque.json"
itens = []
proximo_id = [1]
TIPOS = ["Teclado Novo","Teclado Usado","Mouse Novo","Mouse Usado","PC","Monitor","Fonte de PC","Fonte de Chromebook","Outro"]
UNIDADES = ["01-Unidade Colegio","02-Creche Vila da Penha","03-Escola Vila da Penha","04-Escola Cachambi","05-Unidade Vila Isabel","06-Creche Cachambi","07-Unidade Vila Valqueire - Quiririm","08-Unidade Vila Valqueire - Center"]

def hora_brasil(): return (datetime.now(timezone.utc) - timedelta(hours=3)).replace(tzinfo=None)
def salvar():
    with open(ARQUIVO, "w", encoding="utf-8") as f: json.dump({"itens": itens, "proximo_id": proximo_id[0]}, f, ensure_ascii=False)
def carregar():
    if os.path.exists(ARQUIVO):
        try:
            with open(ARQUIVO, "r", encoding="utf-8") as f: d = json.load(f)
            itens.clear(); itens.extend(d.get("itens", [])); proximo_id[0] = d.get("proximo_id", 1)
        except: pass
carregar()
def foto_para_base64(arquivo):
    if arquivo and arquivo.filename:
        return f"data:{arquivo.mimetype or 'image/jpeg'};base64," + base64.b64encode(arquivo.read()).decode()
    return ""

@app.route("/estoque")
def estoque_index():
    filtro = request.args.get("filtro", "Todos"); filtro_unidade = request.args.get("unidade", "Todas")
    opcoes_tipo = "".join([f"<option>{t}</option>" for t in TIPOS]); opcoes_unidade = "".join([f"<option>{u}</option>" for u in UNIDADES])
    html = f"""<meta name="viewport" content="width=device-width, initial-scale=1"><style>*{{box-sizing:border-box}} body{{font-family:Arial; background:#5C2E12; margin:0; padding:0}} .box{{max-width:700px; margin:0 auto; padding:12px}} .titulo{{color:white; text-align:center; font-size:22px; font-weight:bold; margin:10px 0}} .resumo{{display:flex; flex-wrap:wrap; gap:6px; margin-bottom:10px}} .resumo div{{background:white; border-radius:8px; padding:8px; flex:1 1 30%; text-align:center; font-size:13px}} .card{{background:white; border-radius:10px; padding:12px; margin-bottom:10px}} .card img{{width:100%; border-radius:8px; margin:8px 0}} input,select,textarea{{width:100%; padding:10px; margin:4px 0; border:1px solid #ccc; border-radius:6px; font-size:15px}} button{{width:100%; padding:11px; border:none; border-radius:6px; font-weight:bold; font-size:15px; cursor:pointer}} .botoes{{display:flex; gap:6px; margin-top:8px}} .botoes form{{flex:1}} .badge{{padding:4px 10px; border-radius:20px; font-weight:bold; font-size:12px; color:white}} .filtros{{display:flex; flex-wrap:wrap; gap:6px; margin-bottom:10px}} .filtros a{{background:white; color:#5C2E12; padding:8px 12px; border-radius:20px; text-decoration:none; font-weight:bold; font-size:13px}} .secao{{color:white; font-weight:bold; font-size:16px; margin:14px 0 8px 0}} .qtd-box{{display:flex; gap:6px; align-items:center; margin-top:10px; background:#f2f2f2; padding:8px; border-radius:8px}} .qtd-box form{{flex:1}} .qtd-box input{{text-align:center; font-weight:bold; font-size:17px; margin:0}} .voltar{{display:block;background:white;color:#5C2E12;text-align:center;padding:11px;border-radius:8px;text-decoration:none;font-weight:bold;margin-bottom:10px}}</style><div class="box"><a class="voltar" href="/">← Voltar para o Euclides Play</a><div class="titulo">BALANCO DE ESTOQUE - TI</div><div class="secao">Resumo por unidade</div><div class="resumo">"""
    for u in UNIDADES:
        total_u = sum([i['quantidade'] for i in itens if i.get('unidade') == u and i['status'] in ('Estoque Novo', 'Reutilizavel')]); desc_u = sum([i['quantidade'] for i in itens if i.get('unidade') == u and i['status'] == 'Descarte'])
        html += f"<div><b>{u}</b><br>Em estoque: {total_u}<br>Descartes: {desc_u}</div>"
    html += """</div><div class="secao">Resumo geral por item</div><div class="resumo">"""
    for t in TIPOS:
        total = sum([i['quantidade'] for i in itens if i['tipo'] == t and i['status'] in ('Estoque Novo', 'Reutilizavel')]); html += f"<div><b>{t}</b><br>Em estoque: {total}</div>"
    total_novo = sum([i['quantidade'] for i in itens if i['status'] == 'Estoque Novo']); total_reut = sum([i['quantidade'] for i in itens if i['status'] == 'Reutilizavel']); total_desc = sum([i['quantidade'] for i in itens if i['status'] == 'Descarte'])
    html += f"""<div style="background:#d4edda;"><b>Estoque Novo</b><br>{total_novo}</div><div style="background:#cce5ff;"><b>Reutilizaveis</b><br>{total_reut}</div><div style="background:#f8d7da;"><b>Descartes</b><br>{total_desc}</div></div><div class="filtros"><a href="/estoque?filtro=Todos&unidade=Todas">Todos</a><a href="/estoque?filtro=Estoque Novo&unidade={filtro_unidade}">Estoque Novo</a><a href="/estoque?filtro=Reutilizavel&unidade={filtro_unidade}">Reutilizaveis</a><a href="/estoque?filtro=Descarte&unidade={filtro_unidade}">Descartes</a></div><div class="filtros">"""
    for u in UNIDADES: html += f"<a href='/estoque?filtro={filtro}&unidade={u}'>{u}</a>"
    html += f"""</div><div class="card"><b>Cadastrar item</b><form action="/estoque/cadastrar" method="post" enctype="multipart/form-data"><select name="unidade" required><option value="">Selecione a Unidade</option>{opcoes_unidade}</select><select name="tipo" id="tipoSelect" onchange="verificarPC()" required>{opcoes_tipo}</select><input name="descricao" placeholder="Descricao ex: Teclado Dell preto" required><input name="serial" id="serialInput" placeholder="Numero de serial do PC"><input name="quantidade" type="number" min="1" value="1" required><select name="status" required><option>Estoque Novo</option><option>Reutilizavel</option><option>Descarte</option></select><textarea name="motivo" placeholder="Motivo do descarte ou observacao"></textarea><label style="font-size:13px; font-weight:bold;">Foto do item:</label><input name="foto" type="file" accept="image/*" capture="environment"><button style="background:#00aaff; color:white;">Salvar no estoque</button></form></div><script>function verificarPC(){{var t=document.getElementById('tipoSelect').value; var s=document.getElementById('serialInput'); if(t=='PC'){{s.placeholder='Numero de serial do PC - obrigatorio'; s.required=true; s.style.border='2px solid #00aaff';}} else {{s.placeholder='Numero de serial (se tiver)'; s.required=false; s.style.border='1px solid #ccc';}}}} verificarPC();</script>"""
    for i in itens:
        if filtro != "Todos" and i['status'] != filtro: continue
        if filtro_unidade != "Todas" and i.get('unidade', '') != filtro_unidade: continue
        cor = "#28a745" if i['status'] == "Estoque Novo" else "#00aaff" if i['status'] == "Reutilizavel" else "#dc3545"
        foto_html = f"<img src='{i['foto']}'>" if i.get('foto') else ""; motivo_html = f"<div style='background:#fff3cd; padding:8px; border-radius:6px;'><b>Motivo:</b> {i['motivo']}</div>" if i.get('motivo') else ""; serial_html = f"<br>Serial: <b>{i['serial']}</b>" if i.get('serial') else ""
        html += f"""<div class="card"><b style="font-size:17px;">{i['tipo']} - {i['descricao']}</b>{serial_html}<br>Unidade: <b>{i.get('unidade','Sem unidade')}</b><br>Quantidade: <b>{i['quantidade']}</b> | Data: {i['data']}<br><span class="badge" style="background:{cor};">{i['status']}</span>{foto_html}{motivo_html}<div class="qtd-box"><form action="/estoque/quantidade/{i['id']}/menos" method="post"><button style="background:#dc3545; color:white; font-size:18px;">-1</button></form><form action="/estoque/quantidade/{i['id']}/definir" method="post" style="display:flex; gap:4px; flex:2;"><input name="nova_quantidade" type="number" min="0" value="{i['quantidade']}"><button style="background:#5C2E12; color:white;">Salvar Qtd</button></form><form action="/estoque/quantidade/{i['id']}/mais" method="post"><button style="background:#28a745; color:white; font-size:18px;">+1</button></form></div><div class="botoes"><form action="/estoque/status/{i['id']}/Estoque Novo" method="post"><button style="background:#28a745; color:white;">Estoque Novo</button></form><form action="/estoque/status/{i['id']}/Reutilizavel" method="post"><button style="background:#00aaff; color:white;">Reutilizavel</button></form><form action="/estoque/status/{i['id']}/Descarte" method="post"><button style="background:#dc3545; color:white;">Descartar</button></form></div><form action="/estoque/excluir/{i['id']}" method="post" style="margin-top:6px;"><button style="background:#333; color:white;">Excluir</button></form></div>"""
    html += "</div>"
    return render_template_string(html)

@app.route("/estoque/cadastrar", methods=["POST"])
def estoque_cadastrar():
    itens.append({"id": proximo_id[0], "unidade": request.form['unidade'], "tipo": request.form['tipo'], "descricao": request.form['descricao'], "serial": request.form.get('serial', '').strip(), "quantidade": int(request.form['quantidade']), "status": request.form['status'], "motivo": request.form.get('motivo', '').strip(), "foto": foto_para_base64(request.files.get('foto')), "data": hora_brasil().strftime('%d/%m/%Y %H:%M')})
    proximo_id[0] += 1; salvar(); return redirect(url_for('estoque_index'))

@app.route("/estoque/quantidade/<int:id>/<acao>", methods=["POST"])
def mudar_quantidade(id, acao):
    for i in itens:
        if i['id'] == id:
            if acao == "mais": i['quantidade'] += 1
            elif acao == "menos" and i['quantidade'] > 0: i['quantidade'] -= 1
            elif acao == "definir":
                try:
                    nova = int(request.form.get('nova_quantidade', i['quantidade']))
                    if nova >= 0: i['quantidade'] = nova
                except: pass
            break
    salvar(); return redirect(url_for('estoque_index'))

@app.route("/estoque/status/<int:id>/<status>", methods=["POST"])
def mudar_status(id, status):
    for i in itens:
        if i['id'] == id: i['status'] = status; break
    salvar(); return redirect(url_for('estoque_index'))

@app.route("/estoque/excluir/<int:id>", methods=["POST"])
def estoque_excluir(id):
    global itens
    itens = [i for i in itens if i['id'] != id]; salvar(); return redirect(url_for('estoque_index'))

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000)
