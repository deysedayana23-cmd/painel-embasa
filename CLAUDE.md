# Painel EMBASA – instruções para o Claude

Leia este arquivo inteiro antes de qualquer alteração. Ele vale para qualquer conta/sessão do Claude.
Para encerrar SS no SCI e montar a lista "SS de hoje", leia também PASSAGEM_SCI.md.

## Regra número 1: sincronizar antes e publicar logo depois
Este painel é alterado a partir de MAIS DE UMA conta do Claude. Por isso:
1. **Antes de qualquer alteração**: `git pull origin main` e confira a versão que está no ar
   (`VERSAO_PAINEL` no index.html do repositório ≟ "Versão X" que o site mostra). Nunca edite
   em cima de uma cópia antiga da sessão.
2. **Logo depois de cada alteração aprovada**: commit + `git push origin HEAD:main`. Não deixe
   mudança pronta sem publicar — a outra conta não vê o que não foi enviado.
3. Se o push for rejeitado (non-fast-forward), faça `git pull --rebase` e resolva; nunca use force push.

## O que é
- App dos funcionários de campo/escritório da EMBASA São Desidério (gerente: Deyse).
- Front-end: um único `index.html` (HTML+JS puro), publicado no GitHub Pages
  (https://deysedayana23-cmd.github.io/painel-embasa/). Publicar = push na branch main.
- Back-end: Google Apps Script (`Codigo.gs` é cópia de referência; o script roda na conta da Deyse)
  sobre a planilha Google "Painel EMBASA". Ações da API: `listar`, `gravarVarias`, `salvarFoto`, etc.
  Evite mudar o back-end; prefira "linhas de controle" nas abas existentes (padrão já usado:
  usuário `__controle__`, texto `acao:linha[:dados]`).

## Versão (obrigatório em TODA publicação)
- Trocar `VERSAO_PAINEL = "dd/mm HHhMM"` e o rodapé `>Versão dd/mm HHhMM<` (os dois juntos; hora de
  America/Bahia; o texto precisa ser DIFERENTE do anterior, a checagem compara com `!==`).
- Cuidado ao trocar: use regex exato (`const VERSAO_PAINEL = "\d\d/\d\d \d\dh\d\d";`). Uma troca
  malfeita já quebrou a função `checarVersaoSilenciosa` e o painel parou de abrir.
- Depois de editar, checar sintaxe:
  `node -e "const h=require('fs').readFileSync('index.html','utf8');[...h.matchAll(/<script(?![^>]*src)[^>]*>([\s\S]*?)<\/script>/g)].forEach(m=>new Function(m[1]));console.log('ok')"`
- O site demora ~2 min para atualizar (GitHub Pages). O usuário precisa fechar e reabrir o app.

## Como trabalhar
- Testar cada mudança numa cópia local com dados falsos (fakeApi) antes de publicar; nunca testar
  direto na planilha de produção.
- Combinar as mudanças com a Deyse no chat antes; ela costuma pedir uma por vez ("Publique").
- Se uma mudança puder apagar/perder dados já lançados pelos funcionários, avisar antes de aplicar.
- Nunca colocar senhas, CPF ou dados pessoais no repositório (ele é público). As credenciais da
  telemetria ficam só na aba Telemetria da planilha.

## Estrutura (resumo)
- Planilha: abas SSAbertas (SS dos Excels do SCI), ExecucaoCampo (marcações: assumida/executada/
  digitada/…; também linhas de controle, ex.: "excluida (gerente)"), EncerrarSS (pedidos de
  encerramento do campo), PedidoSS, PedidoInativa, ServicosUrgentes, Ocorrencias, Almoxarifado,
  Quimicos, DebitosCorte, Telemetria, ImportSCIStatus (log das importações por unidade).
- Importação: botão "Excel do SCI para atualização da IA" por unidade (São Desidério, Angico,
  Catolândia, Baianópolis + listas especiais). Cada botão só aceita Excel da própria unidade
  (SCI_LOCS_ESPERADAS); Excel de outra unidade dispara aviso forte, pois remove do painel as SS
  da unidade que não vierem no arquivo.
- Times: São Desidério = Luzenildo/Joaquim (comercial) e Carlito/Francisco (operacional);
  Angico = Ramon/Renato; Catolândia + Buriti Cortado + Mozondó = Isaque;
  Baianópolis + São Marcos + Passagem de Pedra = Ivo Carlos/Jânio Gualberto.
  O destino da SS segue a localidade/setor da própria SS (unidadeDaLoc/grupoDono), não o botão do Excel.
- Telas: digitadores (Deyse, Thiago/Tiago, Igor, Oséias) e agentes de campo usam grade 2×2
  (gradeThiago/ehDigitador4/ehAgenteCampo em mostrarMenu). "SS exclusivas para Thiago encerrar" =
  ligações novas executadas. Telemetria só para São Desidério. Pendências de aprovação e exclusões
  de SS/demandas são só da Deyse (MODO_GERENTE + usuário deyse).
- "Zerar listas": constante SSP_ZERADO_EM + sspAntesDoZero/sspDepoisDoZero (último zero:
  2026-11-10T23:21:00Z). Para zerar de novo, atualize a constante — não apague linhas da planilha.
- Corte: em São Desidério só pelo Digiteam; Baianópolis/Catolândia podem encerrar pelo painel com
  leitura. Corte não pode ser encerrado em lote no SCI.

## Mudanças de 12/12/2026 (conta nova do Claude)
- Leiturista: **Matheus** (até 12/12 era o Sinval). O código aceita "matheus", "mateus" e os nomes antigos; demandas antigas
  mandadas para "Sinval" aparecem para o Matheus. A linha da aba Usuarios deve ter usuário `matheus` e nome `Matheus`.
- Telemetria: a equipe vê CARDS. A rotina grava na aba Telemetria a linha de controle
  `__dados__ | quando ISO | {"pontos":[{"nome","local","estado":"ok|alerta|critico|sem_sinal","itens":[{"r","v","u"}],"obs"}]} | quem`.
  Usuário e senha do site só aparecem para a gerência.
- Localizações: `carregarBaseLocalizacao` junta a aba LocalizacaoMatricula. Com foto da fachada = confirmada (não pede de novo);
  só coordenada = aparece e continua pedindo a foto; link curto do Google = a rotina diária converte e grava na BaseLocalizacao.
- Mapas por localidade (mapa-*.html): canvas, botões de filtro ("com foto", "sem lote") e fotos ao vivo da planilha
  (usam o login salvo do painel). Se algum mapa for gerado de novo no modelo antigo, rode `python3 ferramentas/melhorar_mapas.py` na pasta do repositório para aplicar o painel novo.
- Almoxarifado: só 3 botões grandes (Adicionar, Retirar, Corrigir saldo = linha "Contagem (correção de saldo)").
  Produto novo vira código "N-NOME". Estoque geral, pedido e histórico ficam em "Mais opções".
- Uso do painel: uma linha por pessoa por dia na aba Historico ("uso do painel", JSON com toques por botão).
- SS devolvida ao funcionário: linha de controle na EncerrarSS
  `quando | __controle__ | SS | tipo | localidade | devolvida:<linha do pedido ou 0>:<observação> | controle | usuário do funcionário | ""`.
  O funcionário vê um aviso vermelho no início do painel e responde; a resposta vira pedido novo "[CORREÇÃO DA DEVOLUÇÃO] …"
  e a linha `respondida:<linha da devolução>` fecha a devolução. Função para a rotina: `devDevolver(ss, tipo, loc, linha, obs, usuario)`.

## Mudanças de 14/12/2026
- Lista "SS de hoje" compacta (ddCompactar/ddAbrir): uma linha por SS; toca e abre só aquela.
- 2ª via nas SS de corte e revisão de corte (dd2aViaBotao/dd2aViaEnviar): o PDF vai ANEXADO no WhatsApp pelo menu Compartilhar do celular (navigator.share com files). O arquivo vem do servidor pela ação baixarArquivo (Apps Script, versão 17), que só entrega PDF da pasta "Fotos Painel EMBASA" (gravado por salvarFoto). Celular sem esse recurso: wa.me com o texto e o link direto do PDF.
- Botão "📄 2ª via de conta" (TELAS.pedido2aVia; funções p2v*): pedido por matrícula ou hidrômetro, com WhatsApp do cliente opcional (digitado ou escolhido nos contatos pelo Contact Picker, só Android/Chrome). Aba SegundaVia: A id | B pedido em | C quem pediu | D número | E tipo | F WhatsApp | G obs | H situação | I matrícula | J nome | K endereço | L contas | M total | N link do PDF | O atendido em | P mensagem; vale a última linha de cada id. A rotina agendada de 8h31/12h31/17h31 (seg a sex) emite no SCI (tela CLI) a 2ª via de todas as contas em aberto e grava Pronta, Sem débito, Não encontrada ou Erro. Nunca gravar CPF.
- Voltar do celular (history.pushState/popstate, no fim do script principal, antes do entrarAutomatico): cada tela aberta por toque cria uma entrada; o voltar do celular fecha a SS aberta ou clica no "← Voltar" do painel; no menu principal, o 1º voltar avisa e o 2º sai.
- Menu da equipe (fim de mostrarMenu, antes de window.menuNaTela): fora do modo gerente saem ssWhats, ssVenc*, "Solicitação no SCI", pedirSS (menos leiturista), solicitarSS, locMatricula, locHidrometro, semLocal/semLocalizacao e a tela antiga segundaVia. Perfil operador_sd_proprio: só Telemetria, Serviços da ETA, Mapa completo e, em Outros, Férias, Pedido à UNBA, Escala de turno, Hora extra, RILC e Reforma ou conserto.
- Aba Rotinas (Rotina | Início | Fim | Situação | Observação): trava das rotinas agendadas que usam o SCI (uma de cada vez; vale a última linha de cada rotina).
- Agendamentos (America/Bahia) – desde 19/12/2026 só na conta nova (a conta antiga foi desativada): 5h47 rotina da manhã (todo dia); 11h47 meio-dia + análise/retidas do Webrol (todo dia); 14h17 tarde (seg a sex); 17h47 fim do dia (todo dia); 8h57/10h57/14h57 rondas WhatsApp e e-mail; 20h47 ronda da noite (fotos no SCI e mapa); telemetria 6h57/9h57/14h57/17h57 (card no painel e no grupo El São Desidério; o Customer 'embasa.in' é digitado pela rotina); segunda 4h47 inativas no painel; quarta 15h17 notificações de débito; dia 1º e dia 3 8h17 SP; liberação das rotas do Mateus no Webrol às 6h47 no dia seguinte à preparação. Após cada atualização do painel, aviso por WhatsApp a cada funcionário com o resumo das SS. A rotina de 2ª via (8h31/12h31/17h31) era da conta antiga e não existe mais.

- VPN (FortiClient VPN no notebook): quando o SCI/Webrol não abre (ERR_NAME_NOT_RESOLVED), abrir o FortiClient (senha salva) e clicar **Conectar**; a tela volta pedindo Conectar de novo — clicar **Conectar uma segunda vez** (são 2 cliques). Esperar aparecer "Desconectar"/Status 100%. Vale também quando a VPN cair no meio da rotina. Nunca digitar a senha.

## Mudanças de 21/12/2026 (operadores de ETA)
- Painel novo por grupos (menuGruposEta/htmlGruposEta), liberado por `ETAS_PAINEL_NOVO` (hoje só "sd"). Para Mozondó e Angico, acrescentar "mozondo" e "angico" depois do ok da Deyse.
- Escalas até 31/12/2027: plantaoSD (dia Igor/Oséias; noite = escala Rio São Francisco da GPEP, A Jânio Lima, B Eduardo, C Acácio), plantaoAngico (21/12/2026 = Ramon, alterna com Renato), turnoMozondo.
- Aba Historico, título na coluna C e JSON na D: "recebimento de plantão", "anormalidade do plantão", "coleta bacteriológica"/"coleta retirada", "limpeza de unidade" (LIMPEZA_DIAS = 15), "visita de unidade", "pedido de formulário"/"situação de formulário", "pedido de férias". Função para a rotina: `obsEquipeLista(dias)`.
- Aba Leituras: leituras das 7h de SD (LEIT7_SD, vazão em m³/h), Coelba e pressão do Angico, "XX – Lavagem do filtro N" (duração em minutos). 6ª coluna = hora da digitação; na aba Niveis também.
- Aba Conserto: pedidos com "Resp.: ..." na coluna G vêm de Manutenção e reforma. Aba ChecklistVeiculo: 11ª coluna = JSON {hora, tanque, fotos}.
- Produto químico: saldo reiniciado em 21/12/2026 (cópia na aba Quimicos_historico_ate_21-12-2026). Texto único das 8h: `quim3Texto(await quim3Dados())`; pede o produto quando dura até 3 dias. Flúor do Angico: QUIM_SEM_USO.
- WhatsApp da gerente para a reclamação Coelba: aba Config, linha whatsapp_gerente (ainda não criada). Nunca pôr telefone neste repositório.
- Relatório do mês (3 formulários do dia 1º): `d = await relMesDados(k, "aaaa-mm")` e `relMesTexto(k, mes, d)`; k = sd, angico ou mozondo. Diário na aba Historico: "físico-químico água bruta" e "físico-químico água tratada". Dezembro/2026: estoque de 1 a 21/12 em "estoque dezembro/2026", sem mexer no saldo. NUNCA lançar retiradas de antes de 21/12 na aba Quimicos (desconta duas vezes).
- Fotos dos papéis do Angico (Siságua e coleta dos filtros), por dia: aba Historico, "foto de papel" {eta, tipo: sisagua|turb|bact, dia, fotos}. O escritório lê as fotos e digita nos formulários do dia; número ilegível se pergunta, não se deduz.
- Limpezas: LIMPEZA_AGENDA divide as unidades entre Oséias e Igor e dá a 1ª data; `limpezaData(unidade, últimaISO)` dá o próximo dia. SS no SCI não são geradas por aqui.
- Pontos de coleta da rede: lista na planilha (Historico, "lista de pontos de coleta" {pontos:[{c,e,q,ss}]}, vale a última) e visitas em "visita de ponto de coleta". Endereços não vão para o repositório.
- Painel novo nas 3 ETAs (carro e moto só em São Desidério). Mozondó: 3 filtros; leituras das 7h = macro da saída, "MZD – Vazão macro saída" (m³/h) e Buriti Cortado.
- "situação do Jupiter" na aba Historico {eta, ate, falta, conferir, bact}: gravada pelo Claude depois de consultar o Jupiter.
- Rede (menuRede): "cloro diário" {loc, hora, ponto, cl}, "descarga de água" {tipo, local, ref, ini, fim, gps, fotos} e visitas de pontos com gps, tudo na aba Historico. Lista de pontos: cada item tem l (localidade) e q (responsável; "Ramon e Renato" = os dois).
- Fotos para o escritório digitar no Jupiter: PAPEL_LOCAL (Angico: sisagua e turb = coleta dos filtros; Mozondó, sem computador: sisagua, turb e bact; Catolândia e Baianópolis: bact). "foto de papel" com eta = angico, mozondo, catolandia ou baianopolis.
- Horários certos: Angico, ETA 5h às 17h de 2 em 2 horas e filtro 5, 9, 13 e 17h. Hora errada na foto: avisar a Deyse; nunca trocar a hora na digitação.
- Telemetria para todos (27/12): o botão só leva `grupo: "consultar"` quando o menu da pessoa já usa grupos (ETAs). Em menu sem grupos, um botão com grupo esconde todos os outros (foi o erro do painel do Matheus, criado em 26/12). Ao pôr botão para todos, testar um perfil com grupos e um sem.
- Diâmetro da rede (27/12): em "Abrir ou encerrar SS", vazamento de rede em Abrir e encerrar ou Só encerrar exige `ss2_diam` (mm); vai na observação como "Diâmetro da rede: N mm". O SCI não encerra sem ele. "Só abrir" não pede.
- Vazamento de ramal (27/12): na mesma tela, Abrir e encerrar e Só encerrar exigem pavimento da rua, da calçada e da parede (`SS2_RAMAL`), a leitura do hidrômetro (`ss2_leit_ramal`) e o diâmetro `ss2_diam_ramal`, que já vem com 20.
- Recebimento de plantão (27/12, Deyse): pelo menos 1 foto obrigatória em CADA item, nas 3 ETAs (salvarPlantao/plFotoVer). "Outras fotos" continua opcional.
- Débito pago (27/12, Deyse): corte não executado por débito pago só com o comprovante anexado (imagem ou PDF; funções cpg*). O link vai na coluna J da EncerrarSS; sem sinal, o arquivo fica no IndexedDB "painelComprovantes" e a linha só sobe depois dele. Outro motivo tem campo próprio.
- ETAs sem internet (27/12, Deyse): fila em IndexedDB "painelFila" (funções fila*, dentro de chamarApi), só para operadores de ETA e abas de FILA_ABAS. Fotos viram "fila-foto:<id>" até subir. Leitura sem sinal usa a cópia guardada. Barra no rodapé mostra o que falta enviar; sair do login fica bloqueado com fila. sw.js abre a versão guardada também com sinal fraco (8 s).
- Revisão de leitura (28/12, Deyse): botão só do Oséias (`TELAS.revisaoLeitura`, funções rev*). Lista as SS 57/2 (REVISAO DE LEITURA) de São Desidério da SSAbertas, com localização e fachada quando existem; leitura e foto obrigatórias. Foto da fachada opcional: 2º link na coluna J e, com GPS, linha na LocalizacaoMatricula. O retorno vai para a EncerrarSS ("REVISÃO DE LEITURA – leitura N – matrícula M", foto na coluna J): anexar a foto e encerrar no SCI, e digitar a leitura no Webrol (Operações > Revisão > Alteração). Essas SS não vão ao Digiteam.
- Flúor (29/12, Deyse, pedido do Alan): voltou só no lançamento e no estoque da ETA Mozondó (ETAS_LANCAM_FLUOR, produtosLancar, produtosDaEta). SEM_FLUOR continua true: fora da cobrança, do "Não usei", das outras ETAs e do texto das 8h.
- Pedido de SS (29/12, Deyse): SS nova (só abrir, ou abrir e encerrar) é só pelo WhatsApp do escritório. As telas antigas de pedir SS mostram AVISO_SS_WHATS; em ssPedido ficou só "encerrar" (SS já gerada). Não recolocar.
- Corte (29/12, Deyse): a pergunta "Como foi feito o corte" saiu do encerramento.
- Conta retida (29/12, Deyse): tela `retidaFoto` (leiturista), 1º botão do menu. Nº do hidrômetro, leitura e as 2 fotos são obrigatórios; vão para EntregaRetidas (colunas 13 a 16). Sem sinal, fila no IndexedDB "painelRetidas" (funções ret*). O escritório vê em "Contas retidas a entregar".
- Botões retirados (30/12, Deyse): `tiraBotoes30` (perto de MAIS_GRUPOS, chamada no fim de mostrarMenu) esconde botões por pessoa: equipe de campo, Genildo, operadores da ETA São Desidério, Thiago (só a lista T30_THIAGO fica) e a Deyse. Hora extra, férias, UNBA, RILC, conserto, carro e 2ª via passam a ser pedidos pelo WhatsApp. As telas e os registros continuam; para devolver um botão, tire a tela da lista. Matheus, Ramon, Renato e ETA Mozondó não mudaram.
- Matrículas inativas e cortadas (30/12, Deyse): botões `matInativas` e `matCortadas` para a equipe de campo e o Angico (funções mi*, área em `miEhMinha`), por bairro, com data da atualização no botão. Dados: aba Inativas (enviada por ImportSCI com `sciEnviarLinhas("Inativas", ...)`, colunas de INAT_COLUNAS; "Sit.Água" separa inativa de cortada) e DebitoMatricula (contas e PDF na coluna L). Pedidos em PedidoInativa: religacao, suprimida, sem_hd e 2via. Rotina diária às 6h atualiza as duas abas. O botão antigo "Inativas" saiu dessas pessoas.
- Prazo na SS de hoje (31/12, Deyse): cada SS mostra a data de abertura, o prazo e a contagem regressiva (`ddPzDe`, `ddPzBloco`, atualiza a cada 30 s) e o selo "🔴 URGENTE" quando faltam menos de 24 h ou já venceu, com botão "Ver só as urgentes" (`ddFiltro.urg`). Corte por falta de pagamento mostra data e prazo, mas sem o selo. O prazo vem de `cestaFim` (religação, vazamento e falta de água: 24 h da abertura; o resto: prazo do SCI).
- Tarja "NO DIGITEAM": depende da coluna F da SSAbertas = "Programada". Depois de despachar no Digiteam, refazer a importação da unidade. SS de Buriti Cortado que estiver na unidade São Desidério ou Baianópolis no SCI: incluir também no envio de Catolândia (ou enviar Baianópolis por último), senão a importação de Catolândia a marca como "Saiu do SCI".
- Débito nas SS de corte e revisão (31/12, Deyse): `ddBlocoDebito` mostra tabela com referência, vencimento, valor e dias em atraso (contados no dia, por `debRefs`). Nas telas fora da "SS de hoje" (lista de SS, cesta, SS pendentes) o lugar é `debLugar(ss, mat, tipo)`, preenchido por `debPreencher`. Matrícula sem linha na DebitoMatricula mostra "ainda sem os dados": toda SS nova de corte ou revisão precisa ter a linha gravada pela rotina.
- WhatsApp do cliente no corte (31/12, Deyse): quando o funcionário manda o número (TelefoneCliente, coluna I = WZC_TXT), o corte NÃO é executado em campo; a tela mostra "🚫 NÃO EXECUTE ESTE CORTE" em todos os celulares (`wzcLerServidor`) e o escritório cobra o cliente pelo WhatsApp.
- Cortes no painel do Carlito (31/12, Deyse): `ddAreaDoUsuario` do Carlito inclui "CORTE POR FALTA DE PAG", para ele mandar o WhatsApp do cliente. O aviso do topo com data e hora da atualização do SCI passou a valer também para São Desidério (AVISO_SCI_GRUPOS).
- Cortes sem execução até 04/01/2027 (31/12, Deyse): constante `CZ_ATE`. Enquanto vale, o corte por falta de pagamento sai da "SS de hoje" e fica só na tela `cortesZap` (funções cz*, 1º botão da equipe e da Deyse, que vê São Desidério): cliente, rua, bairro, hidrômetro, débitos e o campo do WhatsApp; sem 2ª via, localização nem executado. Telefone mandado por um trava para os outros ("Um colaborador já passou o telefone"). Os números vão para TelefoneCliente (coluna I = WZC_TXT, coluna G = pendente): a rotina salva o telefone no SCI e manda ao cliente titular, hidrômetro, débitos e o PDF. Na data, tudo volta sozinho.
- Abastecimento (31/12, Deyse): liberado em qualquer dia, sem autorização (`abaDiaLiberado` sempre verdadeiro). Pedidos antigos de autorização não aparecem nem contam; divergência de saldo e crédito a pedir continuam.
- Virada do ano (31/12, Deyse): demandas de antes de 30/12/2026 saíram do painel sem apagar linhas da planilha: PedidoSS cancelado, ServicosUrgentes `excluido:N`, devoluções `respondida:N:baixa…`, divergências de abastecimento e EPI encerrados. Ferramentas e PedidoMaterial antigos aparecem como "encerrado na virada do ano" (`PED_ANO_FECHADO`); 2ª via antiga = situação "Cancelada". Cortes, inativas e Agersa não foram mexidos.
- Telefone por matrícula (31/12, Deyse): os números da aba TelefoneCliente valem como corretos. Corte novo de matrícula que já tem telefone mostra "O escritório já tem o WhatsApp" (`wzcMat`) e não pede de novo; isso não coloca o aviso de não executar.
- SS pendente só para quatro pessoas (01/01/2027, Deyse): "SS de hoje" e qualquer botão `ssPend*` aparecem só para Carlito, Renato, Ramon e Genildo (`SS_PAINEL`, `soQuatroSS`, `ssNoPainel`, também na cesta de urgentes). Os demais recebem e encerram pelo Digiteam: toda SS deles precisa ser despachada lá.
- Cortes para todos (01/01/2027, Deyse): a tela `cortesZap` ficou permanente e aparece para toda a equipe, com débitos e o campo do WhatsApp do cliente, cada um com a sua localidade (`czArea`). `CZ_ATE` agora só decide se o corte aparece na "SS de hoje" e os textos.
- 2ª via (01/01/2027, Deyse): o cliente recebe só pelo WhatsApp da EMBASA. Saíram do painel da equipe os botões de mandar 2ª via, abrir PDF, pedir 2ª via e "2ª via de conta"; ficam só no modo gerente. Não recolocar.
- Rotinas agendadas (01/01/2027, Deyse): 6h, atualizar SS pendentes, cortes, débitos e inativas/cortadas; 7h30, mandar a quem tem Digiteam a lista de serviços em aberto para escolher. Passo a passo em ROTINAS.md.
- "SS em aberto" (01/01/2027, Deyse): tela `ssAbertasTodas` (funções sa*), 1º botão só da Deyse: todas as SS abertas das 4 unidades, com busca e filtros, só para consulta (não encerra nem grava). Lê SSAbertas, atualizada pela rotina das 6h.
- Plantão do Carlito (01/01/2027, Deyse): até 03/01/2027 os serviços de São Desidério vão só para ele (`PLANTAO_CARLITO_ATE`), pelo painel e WhatsApp, porque não tem Digiteam; a lista dele inclui religação e falta de água. O resto da equipe de São Desidério está de folga: não mandar serviço.
