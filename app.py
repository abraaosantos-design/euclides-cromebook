from flask import Flask, request, redirect, url_for, render_template_string
from datetime import datetime, timezone, timedelta

app = Flask(__name__)

registros = []
proximo_id = [1]

def cor_status(status):
    if status == "Em uso":
        return "background:green; color:white;"
    if status == "Esqueceu de devolver":
        return "background:yellow; color:black;"
    if status == "Manutenção":
        return "background:orange; color:white;"
    return "background:gray; color:white;"

def hora_brasil():
    return datetime.now(timezone.utc) - timedelta(hours=3)

# UNIDADE 1 - 59 CHROMES
SERIAL_UNIDADE_1 = [
    ("01.12.0058","Acer","NXJHMAA0015242D7852P00"),
    ("01.12.0001","Lenovo","PF24GVA3"),
    ("01.12.0002","Lenovo","PX003477"),
    ("01.12.0003","Lenovo","PX000155"),
    ("01.12.0004","Lenovo","PF24FZR0"),
    ("01.12.0005","Lenovo","PF24K5ER"),
    ("01.12.0006","Lenovo","PX000909"),
    ("01.12.0008","Lenovo","PX20774"),
    ("01.12.0009","Lenovo","PX001210"),
    ("01.12.0010","Acer","NXHOHAL001909357CA9501"),
    ("01.12.0012","Acer","NXHKPAL0021909F19501"),
    ("01.12.0013","Acer","NXH0HAL00190935E639501"),
    ("01.12.0014","Lenovo","PF255DWQ"),
    ("01.12.0016","Lenovo","P209ZLQ7"),
    ("01.12.0019","Lenovo","P299B2W"),
    ("01.12.0020","Lenovo","PF24K0YM"),
    ("01.12.0021","Lenovo","PF24GAQ3"),
    ("01.12.0022","Lenovo","PF24K4C0"),
    ("01.12.0023","Lenovo","PF2257EZ"),
    ("01.12.0024","Lenovo","PF24HRKH"),
    ("01.12.0025","Lenovo","PF24LB80"),
    ("01.12.0027","Lenovo","P20A4G45"),
    ("01.12.0028","Lenovo","PF25X1J7"),
    ("01.12.0029","Acer","NXHAL001904292AC9501"),
    ("01.12.0030","Acer","NXH0HAL00190428D969501"),
    ("01.12.0031","Acer","NXH0HAL00190428DBA9501"),
    ("01.12.0032","Acer","NXH0HAL00190428D6E9501"),
    ("01.12.0033","Acer","NXH0HAL00192052CDB9501"),
    ("01.12.0034","Lenovo","PF255A0X"),
    ("01.12.0035","Acer","NXH0HAL00192052D2E9501"),
    ("01.12.0036","Lenovo","PX020982"),
    ("01.12.0037","Lenovo","PX021092"),
    ("01.12.0038","Lenovo","PX020770"),
    ("01.12.0039","Lenovo","P2099BV1"),
    ("01.12.0040","Lenovo","PF24GE08"),
    ("01.12.0041","Lenovo","PF24GAR3"),
    ("01.12.0042","Lenovo","PF24HW1P"),
    ("01.12.0043","Lenovo","PF24K31S"),
    ("01.12.0044","Lenovo","PX000015"),
    ("01.12.0045","Acer","NXH0HAL0019205256C9501"),
    ("01.12.0046","Lenovo","PX004368"),
    ("01.12.0047","Lenovo","PX000982"),
    ("01.12.0048","Lenovo","PF24K03T"),
    ("01.12.0049","Lenovo","PF24GE0L"),
    ("01.12.0050","Lenovo","PF24JCTE"),
    ("01.12.0051","Lenovo","PF24K1DG"),
    ("01.12.0052","Acer","NXH0HAL00192052D1F9501"),
    ("01.12.0053","Lenovo","PF24GGBF"),
    ("01.12.0054","Lenovo","PF24HW3N"),
    ("01.12.0055","Lenovo","PX000704"),
    ("01.12.0056","Lenovo","PX008909"),
    ("01.12.0057","Acer","NXJHRAA001525254A82P00"),
    ("01.12.0059","Acer","NXH0HAL001920526619501"),
    ("01.12.0060","Lenovo","PF24K449"),
    ("01.12.0061","Lenovo","PX008652"),
    ("01.12.0062","Lenovo","PF24JJ4S"),
    ("01.12.0063","Acer","NXJHMAA001524306482P00"),
    ("01.12.0064","Lenovo","PF253XQC"),
    ("01.12.0065","Lenovo","PF254FGV"),
]

# UNIDADE 3 - 25 CHROMES
SERIAL_UNIDADE_3 = [
    ("03.12.0001","Lenovo","PF24G6BR"),
    ("03.12.0002","Lenovo","P20A4G11"),
    ("03.12.0003","Lenovo","PF24G47"),
    ("03.12.0004","Lenovo","PF253ZQL"),
    ("03.12.0005","Lenovo","PF24HW21"),
    ("03.12.0006","Lenovo","PF24K01C"),
    ("03.12.0007","Lenovo","P20A4G3M"),
    ("03.12.0008","Lenovo","PF255328"),
    ("03.12.0009","Lenovo","P209ZMG0"),
    ("03.12.0010","Lenovo","PF24FZPB"),
    ("03.12.0011","Lenovo","P2099BLW"),
    ("03.12.0012","Lenovo","P2099B98"),
    ("03.12.0013","Lenovo","PF24K1F0"),
    ("03.12.0014","Lenovo","PX000094"),
    ("03.12.0015","Acer","NXAYRAL001206A5A869501"),
    ("03.12.0016","Acer","NXHKPAL00214190A159501"),
    ("03.12.0017","Acer","NXHKPAL002141909BE9501"),
    ("03.12.0018","Acer","NXHKPAL0021419096A9501"),
    ("03.12.0019","Acer","NXHKPAL002141909639501"),
    ("03.12.0020","Acer","NXHKPAL002141909CA9501"),
    ("03.12.0021","Acer","NXAYRAL001205A55249501"),
    ("03.12.0022","Acer","NXHKPAL002141909649501"),
    ("03.12.0023","Acer","NXAYRAL001206A5AAB9501"),
    ("03.12.0024","Acer","NXHKPAL002141909AF9501"),
    ("03.12.0025","Acer","NXHKPAL002141909F49501"),
]

# UNIDADE 4 - 35 CHROMES - SEM SERIAL - 04.12.0001 ATÉ 04.12.0035
SERIAL_UNIDADE_4 = [(f"04.12.{i:04d}", "Sem serial", "Sem serial") for i in range(1, 36)]

SERIAL_UNIDADE_2 = []
SERIAL_UNIDADE_5 = []
SERIAL_UNIDADE_6 = []
SERIAL_UNIDADE_7 = []

def totais_inventario():
    lista = [
        ("Unidade 1 - Colégio", SERIAL_UNIDADE_1),
        ("Unidade 2 - Creche Vila da Penha", SERIAL_UNIDADE_2),
        ("Unidade 3 - Vila da Penha", SERIAL_UNIDADE_3),
        ("Unidade 4 - Cachambi", SERIAL_UNIDADE_4),
        ("Unidade 5 - Vila Isabel", SERIAL_UNIDADE_5),
        ("Unidade 6 - Valqueire", SERIAL_UNIDADE_6),
        ("Unidade 7 - Valqueire", SERIAL_UNIDADE_7),
    ]
    total = sum([len(x[1]) for x in lista])
    return lista, total

def emprestados_por_unidade():
    cont = {f"Unidade {i}": 0 for i in range(1, 8)}
    for r in registros:
        if r['status'] in ('Em uso', 'Esqueceu de devolver', 'Manutenção'):
            for i in range(1, 8):
                if r['unidade'].startswith(f"Unidade {i}"):
                    cont[f"Unidade {i}"] += 1
    return cont

def lista_por_unidade(nome_unidade):
    if nome_unidade.startswith("Unidade 1"): return SERIAL_UNIDADE_1
    if nome_unidade.startswith("Unidade 2"): return SERIAL_UNIDADE_2
    if nome_unidade.startswith("Unidade 3"): return SERIAL_UNIDADE_3
    if nome_unidade.startswith("Unidade 4"): return SERIAL_UNIDADE_4
    if nome_unidade.startswith("Unidade 5"): return SERIAL_UNIDADE_5
    if nome_unidade.startswith("Unidade 6"): return SERIAL_UNIDADE_6
    if nome_unidade.startswith("Unidade 7"): return SERIAL_UNIDADE_7
    return []

@app.route("/")
def index():
    agora = hora_brasil()
    hora_atual = agora.hour
    for r in registros:
        if r['status'] == 'Em uso' and hora_atual >= 18:
            r['status'] = 'Esqueceu de devolver'
    # Opções para o campo de busca livre - todas as unidades juntas
    def opt(lista, prefixo):
        out = ""
        for a,b,c in lista:
            if c == "Sem serial":
                out += f"<option value='{a}'></option>"
            else:
                out += f"<option value='{a} - {c}'></option>"
        return out
    todas_opcoes = opt(SERIAL_UNIDADE_1, "1") + opt(SERIAL_UNIDADE_3, "3") + opt(SERIAL_UNIDADE_4, "4") + opt(SERIAL_UNIDADE_2, "2") + opt(SERIAL_UNIDADE_5, "5") + opt(SERIAL_UNIDADE_6, "6") + opt(SERIAL_UNIDADE_7, "7")
    # Opções separadas por unidade para filtrar quando escolher a unidade
    op1 = "".join([f"<option value='{a} - {c}'></option>" for a,b,c in SERIAL_UNIDADE_1 if c != "Sem serial"] + [f"<option value='{a}'></option>" for a,b,c in SERIAL_UNIDADE_1 if c == "Sem serial"])
    op3 = "".join([f"<option value='{a} - {c}'></option>" for a,b,c in SERIAL_UNIDADE_3])
    op4 = "".join([f"<option value='{a}'></option>" for a,b,c in SERIAL_UNIDADE_4])
    lista_inv, total_inventario = totais_inventario()
    emp = emprestados_por_unidade()
    dados_js = ""
    for nome, itens in lista_inv:
        chave = nome.split(" - ")[0]
        total_u = len(itens)
        emp_u = emp.get(chave, 0)
        disp_u = total_u - emp_u
        dados_js += f"'{nome}': {{total:{total_u}, emp:{emp_u}, disp:{disp_u}}},"
    resumo_unidades = ""
    for nome, itens in lista_inv:
        chave = nome.split(" - ")[0]
        total_u = len(itens)
        emp_u = emp.get(chave, 0)
        disp_u = total_u - emp_u
        cor_disp = "color:red; font-weight:bold;" if emp_u > 0 else "color:green; font-weight:bold;"
        resumo_unidades += f"""<div style="background:white; border-radius:8px; padding:8px; flex:1 1 30%; min-width:100px; text-align:center; font-size:12px;"><b>{chave}</b><br>Total: {total_u}<br>Em uso: {emp_u}<br><span style="{cor_disp}">Disponível: {disp_u}</span></div>"""
    html = f"""
    <meta name="viewport" content="width=device-width, initial-scale=1, maximum-scale=1">
    <style>
    *{{box-sizing:border-box}}
    body{{font-family:Arial; background:#5C2E12; padding:0; margin:0; overflow-x:hidden}}
    .box{{background:#5C2E12; width:100%; margin:0 auto; padding:0 0 10px 0; max-width:700px}}
    .topo-marrom{{text-align:center; padding:14px 0 8px 0}}
    .topo-marrom img{{width:88%; max-width:560px; display:block; margin:0 auto; background:white; border-radius:12px; padding:12px}}
    input,select{{width:100%; padding:9px 12px; margin:4px 0; border:1px solid #ccc; border-radius:6px; font-size:15px; display:block; background:white}}
    button{{padding:10px 14px; border:none; border-radius:6px; cursor:pointer}}
    .lista{{padding:10px 12px 0 12px}}
    .card{{background:white; border-radius:10px; padding:10px 12px; margin-bottom:10px; width:100%}}
    .card-linha{{font-size:14px; margin:3px 0; word-break:break-word; line-height:1.4}}
    .card-nome{{font-size:17px; font-weight:bold}}
    .badge{{padding:5px 12px; border-radius:20px; font-weight:bold; font-size:13px; display:inline-block}}
    .botoes{{display:flex; gap:8px; margin-top:8px}}
    .botoes form{{flex:1}}
    .botoes button{{width:100%; font-weight:bold; font-size:14px}}
    .abas{{display:flex; gap:8px; padding:10px 12px 0 12px}}
    .abas a{{flex:1; text-align:center; padding:12px; border-radius:8px; font-weight:bold; text-decoration:none; font-size:15px}}
    .estoque-box{{background:#fff3cd; border:2px solid #ffcc00; border-radius:10px; padding:10px; margin:10px 12px 0 12px; text-align:center; font-size:15px; display:none}}
    .dica{{font-size:12px; color:white; margin:2px 0 4px 0}}
    </style>
    <div class="box">
    <div class="topo-marrom"><img src="https://raw.githubusercontent.com/abraaosantos-design/euclides-cromebook/main/foto.jpg"></div>
    <p style="color:white; text-align:center; font-weight:bold; margin:0;">Agora em Brasília: {agora.strftime('%d/%m - %H:%M')}</p>
    <div class="abas">
      <a href="/" style="background:white; color:#5C2E12;">📋 Empréstimo</a>
      <a href="/inventario" style="background:#00aaff; color:white;">📦 Inventário Total: {total_inventario}</a>
    </div>
    <div style="display:flex; flex-wrap:wrap; gap:6px; padding:10px 12px 0 12px;">{resumo_unidades}</div>
    <form action="/cadastrar" method="post" style="padding:8px 12px 0 12px;">
        <select name="unidade" id="unidadeSelect" onchange="atualizarSerial(); mostrarEstoque();" required>
            <option value="">Selecione a Unidade</option>
            <option>Unidade 1 - Colégio</option>
            <option>Unidade 2 - Creche Vila da Penha</option>
            <option>Unidade 3 - Vila da Penha</option>
            <option>Unidade 4 - Cachambi</option>
            <option>Unidade 5 - Vila Isabel</option>
            <option>Unidade 6 - Valqueire</option>
            <option>Unidade 7 - Valqueire</option>
        </select>
        <div id="estoqueBox" class="estoque-box"></div>
        <input name="nome" placeholder="Nome do aluno" required>
        <input name="turma" placeholder="Turma ex: 901" required>
        <label style="font-size:12px; font-weight:bold; color:white;">N do Chromebook / Serial - Digite para procurar ou digite um novo:</label>
        <input name="chromebook" id="chromebookInput" list="listaChrome" placeholder="🔍 Digite o número ou serial... ex: 01.12.0001 ou PF24..." autocomplete="off" required>
        <datalist id="listaChrome">{todas_opcoes}</datalist>
        <p class="dica">💡 Pode escrever qualquer serial novo aqui - se não existir, ele vai ser adicionado sozinho no inventário da unidade!</p>
        <select name="tipo_responsavel" id="tipoResp" onchange="verificarLiberado()" required>
            <option>Professor</option>
            <option>Mediador</option>
            <option>Outro / Responsável</option>
            <option>Livre Maker</option>
        </select>
        <input name="nome_responsavel" id="nomeResp" placeholder="Nome do Professor / Mediador">
        <select name="status" id="selectStatus" onchange="pintarSelect()" style="background:green; color:white; font-weight:bold;">
            <option style="background:green; color:white;">Em uso</option>
            <option style="background:yellow; color:black;">Esqueceu de devolver</option>
            <option style="background:orange; color:white;">Manutenção</option>
        </select>
        <button style="background:#00aaff;color:white; width:100%; padding:10px; font-weight:bold; font-size:16px; margin-top:5px;">Cadastrar</button>
    </form>
    <script>
    var dadosEstoque = {{{dados_js}}};
    function mostrarEstoque(){{
        var u = document.getElementById('unidadeSelect').value;
        var box = document.getElementById('estoqueBox');
        if(!u || !dadosEstoque[u]){{ box.style.display='none'; return; }}
        var d = dadosEstoque[u];
        box.style.display='block';
        box.innerHTML = '📦 ' + u + ' — Total: <b>' + d.total + '</b> | Em uso: <b>' + d.emp + '</b> | Disponível: <b style="color:red; font-size:18px;">' + d.disp + '</b>';
    }}
    function atualizarSerial(){{
        var u = document.getElementById('unidadeSelect').value;
        var dl = document.getElementById('listaChrome');
        var inp = document.getElementById('chromebookInput');
        inp.value = '';
        inp.placeholder = '🔍 Digite para procurar na ' + u + ' ou digite um novo...';
        // Filtra a lista pela unidade escolhida
        var op1 = `{op1}`;
        var op3 = `{op3}`;
        var op4 = `{op4}`;
        if(u.includes('Unidade 1')){{ dl.innerHTML = op1; }}
        else if(u.includes('Unidade 3')){{ dl.innerHTML = op3; }}
        else if(u.includes('Unidade 4')){{ dl.innerHTML = op4; }}
        else {{ dl.innerHTML = ''; }}
    }}
    function verificarLiberado(){{
        var t = document.getElementById('tipoResp').value;
        var n = document.getElementById('nomeResp');
        if(t == 'Livre Maker'){{
            n.value = '';
            n.placeholder = 'Livre Maker - não precisa de nome';
            n.style.background = '#e0e0e0';
        }} else {{
            n.placeholder = 'Nome do Professor / Mediador';
            n.style.background = 'white';
        }}
    }}
    function pintarSelect(){{
        var s = document.getElementById('selectStatus');
        if(s.value == 'Em uso'){{ s.style.background='green'; s.style.color='white'; }}
        if(s.value == 'Esqueceu de devolver'){{ s.style.background='yellow'; s.style.color='black'; }}
        if(s.value == 'Manutenção'){{ s.style.background='orange'; s.style.color='white'; }}
    }}
    </script>
    <div class="lista">
    """
    for r in registros:
        estilo = cor_status(r['status'])
        responsavel = r.get('responsavel', '')
        hora = r.get('hora', '')
        html += f"""
        <div class="card">
          <div class="card-linha card-nome">{r['nome']} - Turma {r['turma']}</div>
          <div class="card-linha">🕐 Hora: {hora} | {r['unidade']}</div>
          <div class="card-linha">💻 {r['chromebook']}</div>
          <div class="card-linha">👤 {responsavel}</div>
          <div class="card-linha" style="margin-top:6px;"><span class="badge" style="{estilo}">{r['status']}</span></div>
          <div class="botoes">
            <form action="/devolver/{r['id']}" method="post"><button style="background:#00aaff;color:white">Devolvido</button></form>
            <form action="/excluir/{r['id']}" method="post"><button style="background:red;color:white">Excluir</button></form>
          </div>
        </div>
        """
    html += "</div></div>"
    return render_template_string(html)

@app.route("/inventario")
def inventario():
    lista, total = totais_inventario()
    emp = emprestados_por_unidade()
    total_emp = sum(emp.values())
    total_disp = total - total_emp
    html = f"""
    <meta name="viewport" content="width=device-width, initial-scale=1, maximum-scale=1">
    <style>
    *{{box-sizing:border-box}} body{{font-family:Arial; background:#5C2E12; margin:0; padding:0}}
    .box{{max-width:700px; margin:0 auto; padding:0 0 20px 0}}
    .topo{{text-align:center; padding:14px 0 8px 0}} .topo img{{width:88%; max-width:560px; background:white; border-radius:12px; padding:12px}}
    .abas{{display:flex; gap:8px; padding:10px 12px 0 12px}} .abas a{{flex:1; text-align:center; padding:12px; border-radius:8px; font-weight:bold; text-decoration:none; font-size:15px}}
    .card{{background:white; border-radius:10px; padding:12px; margin:10px 12px 0 12px}}
    .total-geral{{background:#00aaff; color:white; text-align:center; font-size:22px; font-weight:bold; padding:16px; border-radius:10px; margin:10px 12px 0 12px}}
    .linha{{font-size:14px; padding:6px 0; border-bottom:1px solid #eee; word-break:break-word}}
    </style>
    <div class="box">
    <div class="topo"><img src="https://raw.githubusercontent.com/abraaosantos-design/euclides-cromebook/main/foto.jpg"></div>
    <div class="abas">
      <a href="/" style="background:white; color:#5C2E12;">📋 Empréstimo</a>
      <a href="/inventario" style="background:#00aaff; color:white;">📦 Inventário</a>
    </div>
    <div class="total-geral">📦 TOTAL GERAL: {total} Chromebooks<br><span style="font-size:14px;">Em uso: {total_emp} | Disponível: <span style="color:#ffcccc;">{total_disp}</span> | nas 7 Unidades</span></div>
    """
    for nome_unidade, itens in lista:
        chave = nome_unidade.split(" - ")[0]
        emp_u = emp.get(chave, 0)
        disp_u = len(itens) - emp_u
        html += f"""<div class="card"><div style="font-size:18px; font-weight:bold;">{nome_unidade} — <span style="color:#00aaff;">{len(itens)} total</span><br><span style="font-size:14px; font-weight:normal;">Em uso: {emp_u} | Disponível: <span style="color:red; font-weight:bold;">{disp_u}</span></span></div>"""
        if len(itens) == 0:
            html += f"""<div class="linha" style="color:#999;">Nenhum chromebook cadastrado ainda</div>"""
        for codigo, marca, serial in itens:
            if serial == "Sem serial":
                html += f"""<div class="linha">💻 {codigo}</div>"""
            else:
                html += f"""<div class="linha">💻 {codigo} — {marca} — Serial: {serial}</div>"""
        html += "</div>"
    html += "</div>"
    return render_template_string(html)

@app.route("/cadastrar", methods=["POST"])
def cadastrar():
    tipo = request.form.get('tipo_responsavel', 'Professor')
    nome_resp = request.form.get('nome_responsavel', '').strip()
    if tipo == 'Livre Maker':
        responsavel = 'Livre Maker'
    elif nome_resp:
        responsavel = f"{tipo}: {nome_resp}"
    else:
        responsavel = tipo
    hora = hora_brasil().strftime('%H:%M')
    unidade = request.form['unidade']
    chrome = request.form['chromebook'].strip()
    # NOVO: Se o serial digitado não existir, adiciona sozinho no inventário da unidade
    lista = lista_por_unidade(unidade)
    ja_existe = any([chrome == f"{a} - {c}" or chrome == a or chrome == c for a,b,c in lista])
    if chrome and not ja_existe:
        # Tenta separar "numero - serial" se a pessoa digitou assim
        if " - " in chrome:
            partes = chrome.split(" - ", 1)
            lista.append((partes[0], "Novo", partes[1]))
        else:
            lista.append((chrome, "Novo", chrome))
    registros.append({"id": proximo_id[0],"hora": hora,"unidade": unidade,"nome": request.form['nome'],"turma": request.form['turma'],"chromebook": chrome,"responsavel": responsavel,"status": request.form['status']})
    proximo_id[0] += 1
    return redirect(url_for('index'))

@app.route("/devolver/<int:id>", methods=["POST"])
def devolver(id):
    global registros
    registros = [r for r in registros if r['id'] != id]
    return redirect(url_for('index'))

@app.route("/excluir/<int:id>", methods=["POST"])
def excluir(id):
    global registros
    registros = [r for r in registros if r['id'] != id]
    return redirect(url_for('index'))

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000)
