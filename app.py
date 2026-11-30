from flask import Flask, request, redirect, url_for, render_template_string, send_file
from datetime import datetime
from zoneinfo import ZoneInfo
import os

app = Flask(__name__)

@app.route('/foto')
def foto():
    arquivos = os.listdir('.')
    for nome in arquivos:
        if nome.lower().startswith('foto') and nome.lower().endswith(('.jpg','.jpeg','.png','.webp')):
            return send_file(nome, mimetype='image/jpeg')
    return "Foto nao encontrada", 404

registros = []
proximo_id = [1]

def cor_status(status):
    if status == "Em uso":
        return "background:red; color:white;"
    if status == "Devolvido":
        return "background:green; color:white;"
    if status == "Entregue":
        return "background:green; color:white;"
    if status == "Manutenção":
        return "background:yellow; color:black;"
    if status == "Não entregou no dia":
        return "background:purple; color:white;"
    return "background:gray; color:white;"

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

@app.route("/")
def index():
    hora_atual = datetime.now(ZoneInfo("America/Sao_Paulo")).hour
    for r in registros:
        if r['status'] == 'Em uso' and hora_atual >= 17:
            r['status'] = 'Não entregou no dia'
    opcoes1 = "".join([f"<option value='{a} - {c}'>{a} - {c} - {b}</option>" for a,b,c in SERIAL_UNIDADE_1])
    opcoes3 = "".join([f"<option value='{a} - {c}'>{a} - {c} - {b}</option>" for a,b,c in SERIAL_UNIDADE_3])
    html = f"""
    <meta name="viewport" content="width=device-width, initial-scale=1, maximum-scale=1">
    <style>
    *{{box-sizing:border-box}}
    html,body{{width:100%; margin:0; padding:0; overflow-x:hidden}}
    body{{font-family:Arial; background:#5C2E12; padding:0; margin:0}}
    .box{{background:#5C2E12; width:100%; margin:0 auto; padding:0 0 10px 0; border-radius:0; max-width:700px}}
    .topo-marrom{{background:#5C2E12; width:100%; text-align:center; padding:14px 0 8px 0; margin:0}}
    .topo-marrom img{{width:88%; max-width:560px; height:auto; object-fit:contain; display:block; margin:0 auto; background:white; border-radius:12px; padding:12px}}
    input,select{{width:100%; padding:9px 12px; margin:4px 0; border:1px solid #ccc; border-radius:6px; font-size:15px; display:block; background:white}}
    button{{padding:8px 14px; border:none; border-radius:6px; cursor:pointer}}
    .tabela-wrap{{overflow-x:auto; width:100%; -webkit-overflow-scrolling:touch; background:white; border-radius:8px; margin:10px 12px 0 12px; width:calc(100% - 24px)}}
    .tabela-wrap table{{width:100%; min-width:750px; border-collapse:collapse; margin-top:5px; font-size:13px; background:white}}
    th,td{{padding:6px; border-bottom:1px solid #ddd; text-align:center; white-space:nowrap}}
    .badge{{padding:5px 10px; border-radius:20px; font-weight:bold; font-size:12px; white-space:nowrap}}
    .badge-tipo{{padding:4px 8px; border-radius:12px; font-size:11px; font-weight:bold; background:#eee;}}
    @media (min-width: 900px){{
      .box{{max-width:100%; padding:0 15px 20px 15px}}
      .topo-marrom img{{max-width:900px; width:95%}}
      form{{max-width:98%; margin:0 auto; padding:8px 0 0 0 !important}}
      .tabela-wrap{{margin:15px auto 0 auto !important; width:98% !important}}
      .tabela-wrap table{{width:100%; min-width:0; font-size:15px}}
      th,td{{padding:12px 8px; white-space:normal}}
      input,select{{font-size:16px; padding:12px 14px}}
      button{{font-size:15px}}
    }}
    </style>
    <div class="box">
    <div class="topo-marrom">
      <img src="https://raw.githubusercontent.com/abraaosantos-design/euclides-cromebook/main/foto.jpg">
    </div>
    <form action="/cadastrar" method="post" style="padding:8px 12px 0 12px;">
        <select name="unidade" id="unidadeSelect" onchange="atualizarSerial()" required>
            <option value="">Selecione a Unidade</option>
            <option>Unidade 1 - Colégio</option>
            <option>Unidade 2 - Creche Vila da Penha</option>
            <option>Unidade 3 - Vila da Penha</option>
            <option>Unidade 4 - Cachambi</option>
            <option>Unidade 5 - Vila Isabel</option>
            <option>Unidade 6 - Valqueire</option>
            <option>Unidade 7 - Valqueire</option>
        </select>
        <select name="tipo" id="tipoSelect" onchange="mostrarMediado()" required>
            <option value="">Quem está pegando?</option>
            <option>Aluno</option>
            <option>Professor</option>
            <option>Mediador</option>
        </select>
        <input name="nome" id="nomeInput" placeholder="Nome do aluno / professor / mediador" required>
        <div id="mediadoDiv" style="display:none;">
            <label style="font-size:12px; font-weight:bold; color:white;">Alunos mediados (até 3):</label>
            <input name="mediado1" id="mediado1Input" placeholder="Aluno mediado 1 - Ex: Bernardo">
            <input name="mediado2" id="mediado2Input" placeholder="Aluno mediado 2 (se tiver)">
            <input name="mediado3" id="mediado3Input" placeholder="Aluno mediado 3 (se tiver)">
        </div>
        <input name="turma" placeholder="Turma ex: 901 (se for aluno)" >
        <label style="font-size:12px; font-weight:bold; color:white;">Chromebook 1 / Serial - Clique para abrir a aba:</label>
        <select name="chromebook" id="chromebookSelect" required>
            <option value="">Primeiro selecione a Unidade</option>
        </select>
        <div id="crome2Div" style="display:none;">
            <label style="font-size:12px; font-weight:bold; color:white;">Chromebook 2 / Serial (2º aluno):</label>
            <select name="chromebook2" id="chromebook2Select">
                <option value="">Se tiver 2º aluno, escolha o 2º Serial</option>
            </select>
            <label style="font-size:12px; font-weight:bold; color:white;">Chromebook 3 / Serial (3º aluno):</label>
            <select name="chromebook3" id="chromebook3Select">
                <option value="">Se tiver 3º aluno, escolha o 3º Serial</option>
            </select>
        </div>
        <select name="status" id="selectStatus" onchange="pintarSelect()" style="background:red; color:white; font-weight:bold;">
            <option style="background:red; color:white;">Em uso</option>
            <option style="background:yellow; color:black;">Manutenção</option>
        </select>
        <button style="background:#00aaff;color:white; width:100%; padding:10px; font-weight:bold; font-size:16px; margin-top:5px;">Cadastrar</button>
    </form>
    <script>
    var opcoesUnidade1 = `<option value="">Clique aqui e escolha o Serial - Unidade 1</option>{opcoes1}`;
    var opcoesUnidade3 = `<option value="">Clique aqui e escolha o Serial - Unidade 3</option>{opcoes3}`;
    function atualizarSerial(){{
        var u = document.getElementById('unidadeSelect').value;
        var s = document.getElementById('chromebookSelect');
        var s2 = document.getElementById('chromebook2Select');
        var s3 = document.getElementById('chromebook3Select');
        var op2 = `<option value="">Se tiver 2º aluno, escolha o 2º Serial</option>`;
        var op3 = `<option value="">Se tiver 3º aluno, escolha o 3º Serial</option>`;
        if(u.includes('Unidade 1')){{ s.innerHTML = opcoesUnidade1; s2.innerHTML = op2 + opcoesUnidade1; s3.innerHTML = op3 + opcoesUnidade1; }}
        else if(u.includes('Unidade 3')){{ s.innerHTML = opcoesUnidade3; s2.innerHTML = op2 + opcoesUnidade3; s3.innerHTML = op3 + opcoesUnidade3; }}
        else if(u == ''){{ s.innerHTML = '<option value="">Primeiro selecione a Unidade</option>'; s2.innerHTML = op2; s3.innerHTML = op3; }}
        else {{ s.innerHTML = '<option value="">Nenhum serial cadastrado para esta unidade - Vazio</option>'; s2.innerHTML = op2; s3.innerHTML = op3; }}
    }}
    function mostrarMediado(){{
        var t = document.getElementById('tipoSelect').value;
        var div = document.getElementById('mediadoDiv');
        var div2 = document.getElementById('crome2Div');
        var inp1 = document.getElementById('mediado1Input');
        var inp2 = document.getElementById('mediado2Input');
        var inp3 = document.getElementById('mediado3Input');
        var nome = document.getElementById('nomeInput');
        if(t == 'Mediador'){{
            div.style.display = 'block';
            div2.style.display = 'block';
            inp1.required = true;
            nome.placeholder = 'Nome do mediador - Ex: Alessandra';
        }} else if(t == 'Professor'){{
            div.style.display = 'none';
            div2.style.display = 'none';
            inp1.required = false; inp1.value=''; inp2.value=''; inp3.value='';
            nome.placeholder = 'Nome do professor';
        }} else {{
            div.style.display = 'none';
            div2.style.display = 'none';
            inp1.required = false; inp1.value=''; inp2.value=''; inp3.value='';
            nome.placeholder = 'Nome do aluno';
        }}
    }}
    function pintarSelect(){{
        var s = document.getElementById('selectStatus');
        if(s.value == 'Em uso'){{ s.style.background='red'; s.style.color='white'; }}
        if(s.value == 'Manutenção'){{ s.style.background='yellow'; s.style.color='black'; }}
    }}
    function trocarStatus(id, valor){{
        var f = document.createElement('form');
        f.method = 'POST';
        f.action = '/mudar_status/' + id;
        var i = document.createElement('input');
        i.type = 'hidden'; i.name = 'novo_status'; i.value = valor;
        f.appendChild(i);
        document.body.appendChild(f);
        f.submit();
    }}
    </script>
    <div class="tabela-wrap">
    <table>
    <tr><th>ID</th><th>Unidade</th><th>Tipo</th><th>Nome</th><th>Turma</th><th>Chromebook / Serial</th><th>Status</th><th>Hora</th></tr>
    """
    visiveis = [r for r in registros if r['status'] not in ('Entregue','Devolvido')]
    for r in visiveis:
        estilo = cor_status(r['status'])
        html += f"""
        <tr>
        <td>{r['id']}</td>
        <td>{r['unidade']}</td>
        <td><span class="badge-tipo">{r.get('tipo','Aluno')}</span></td>
        <td>{r['nome']}</td>
        <td>{r['turma']}</td>
        <td style="white-space:normal; text-align:left;">{r['chromebook']}</td>
        <td>
            <select onchange="trocarStatus({r['id']}, this.value)" style="width:auto; display:inline-block; padding:7px 12px; font-weight:bold; border-radius:20px; border:none; cursor:pointer; {estilo}">
              <option value="Em uso" {"selected" if r['status']=="Em uso" else ""} style="background:red; color:white;">Em uso</option>
              <option value="Manutenção" {"selected" if r['status']=="Manutenção" else ""} style="background:yellow; color:black;">Manutenção</option>
              <option value="Não entregou no dia" {"selected" if r['status']=="Não entregou no dia" else ""} style="background:purple; color:white;">Não entregou no dia</option>
              <option value="Entregue" style="background:green; color:white;">Entregue</option>
            </select>
        </td>
        <td>{r.get('hora','--')}</td>
        </tr>
        """
    html += "</table></div></div>"
    return render_template_string(html)

@app.route("/cadastrar", methods=["POST"])
def cadastrar():
    hora_brasilia = datetime.now(ZoneInfo("America/Sao_Paulo")).strftime("%H:%M - %d/%m")
    tipo = request.form.get('tipo','Aluno')
    nome = request.form.get('nome','')
    turma = request.form.get('turma','') or '-'
    if tipo == 'Mediador':
        alunos = []
        for k in ['mediado1','mediado2','mediado3']:
            v = request.form.get(k,'').strip()
            if v:
                alunos.append(v)
        if alunos:
            nome_exibir = f"{nome} - mediador de {', '.join(alunos)}"
        else:
            nome_exibir = nome
        # Junta os seriais - 1, 2 ou 3 chromes
        seriais = []
        for k in ['chromebook','chromebook2','chromebook3']:
            v = request.form.get(k,'').strip()
            if v and 'selecione' not in v.lower() and 'escolha' not in v.lower() and 'vazio' not in v.lower():
                seriais.append(v)
        chrome_exibir = "<br>".join(seriais) if seriais else request.form.get('chromebook','')
    else:
        nome_exibir = nome
        chrome_exibir = request.form.get('chromebook','')
    registros.append({"id": proximo_id[0],"unidade": request.form['unidade'],"tipo": tipo,"nome": nome_exibir,"turma": turma,"chromebook": chrome_exibir,"status": request.form['status'],"hora": hora_brasilia})
    proximo_id[0] += 1
    return redirect(url_for('index'))

@app.route("/mudar_status/<int:id>", methods=["POST"])
def mudar_status(id):
    global registros
    novo = request.form.get('novo_status')
    if novo in ('Entregue','Devolvido'):
        registros = [r for r in registros if r['id'] != id]
    else:
        for r in registros:
            if r['id'] == id:
                r['status'] = novo
                break
    return redirect(url_for('index'))

@app.route("/excluir/<int:id>", methods=["POST"])
def excluir(id):
    global registros
    registros = [r for r in registros if r['id'] != id]
    return redirect(url_for('index'))

@app.route("/entregue/<int:id>", methods=["POST"])
def entregue(id):
    global registros
    registros = [r for r in registros if r['id'] != id]
    return redirect(url_for('index'))

@app.route('/inventario')
def inventario():
    dados = SERIAL_UNIDADE_1 + SERIAL_UNIDADE_3
    linhas = "".join([f"<tr><td>{a}</td><td>{b}</td><td>{c}</td></tr>" for a,b,c in dados])
    return f"<html><body style='font-family:Arial;background:#111;color:#fff;padding:20px'><a href='/' style='color:#fff'>← Voltar</a><h1>Inventário - {len(dados)} Notebooks</h1><input id='busca' placeholder='Buscar...' style='width:100%;padding:12px'><table id='tabela' style='width:100%;color:#fff'>{linhas}</table><script>const b=document.getElementById('busca');b.addEventListener('input',()=>{{const q=b.value.toLowerCase();document.querySelectorAll('#tabela tr').forEach(r=>{{r.style.display=r.innerText.toLowerCase().includes(q)?'':'none'}})}});</script></body></html>"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000)
