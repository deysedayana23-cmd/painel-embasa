# Passagem de serviço – encerramento de SS no SCI (para qualquer conta do Claude)

Leia também o CLAUDE.md. Este arquivo resume o que a Deyse já ensinou sobre o SCI.
Repositório público: não coloque aqui senhas, CPF, nomes ou endereços de clientes.

## Como a Deyse quer que funcione
- Fazer tudo sozinho; só perguntar o que ela nunca ensinou. Não "só verificar": SS por SS, encerrar e concluir.
- Nunca digitar senha. Se o SCI pedir login, avisar.
- Não cobrar nada. Nunca encerrar corte em lote. Nunca mandar mensagem a funcionário nem WhatsApp.
- Depois de encerrar no SCI:
  1. aba **EncerrarSS** (colunas G:I): `encerrada (SCI)` | `deyse` | `dd/mm/aaaa - o que foi feito`;
  2. aba **SSAbertas** coluna F = `Encerrada (SCI)` (é isso que tira a SS do painel do funcionário);
  3. tirar a SS do `despacho.json` (lista "📋 SS de hoje") e publicar (commit + push; não muda versão).
- Retornos ficam em EncerrarSS (situacao `pendente`) **e** em ExecucaoCampo (situacao `executada`). Conferir os dois.

## SCI
- https://sciweb.embasanet.ba.gov.br/sci-web/index.xhtml (só abre no Chrome do computador da Deyse, com VPN).
- Encerrar: Atendimento e Serviços > Ordem de Serviço > Encerramento > **Encerrar OS** (nº SS + OS 1). O formulário fica num iframe.
- Leituras: Cadastro Comercial > Matrícula > Análise de Consumo (ACON) > HCON (1ª linha = última leitura).
- Ignorar o alerta "Contrato de Risco". Opção de encerramento: sempre **Encerrar Solicitação de Serviço**.
- Horário dos executados: início = abertura + 15 min; fim = início + 15 min. Se o Digiteam já preencheu, manter.

## Padrões aprovados
| Caso | Como encerrar |
|---|---|
| Corte não executado (pagou) | Não executado, motivo DEBITO PAGO |
| Corte executado | leitura do funcionário; Imóvel Habitado; Falta de Pagamento; Ferrule. Se "leitura não pode ser menor", usar última do HCON |
| Corte a pedido (OS 2) | executado, motivo A Pedido, Não cobrar |
| Revisão, cliente cortado em campo | executada; leitura = última do HCON; Habitado; Ligação Fechada; Abastecimento Não Informada; Forma de Abastecimento Outro Tipo; Ferrule |
| Revisão com religação pedida / funcionário disse que religou | não executada, NORMALIZADO, e encerrar a religação. **Só nesse caso**; senão manda para o funcionário |
| Religação | executada, sem leitura, pavimentos Terra se vazio, **Não cobrar** |
| Religação e o SCI diz "Usuário ligado" | não executada, LIGACAO ATIVA NO SCI |
| "Serviço não executado" / SS aberta por engano / HD já no sistema | não executada, SERVICO EXECUTADO P/ OUTRA OS (+ observação) |
| Recomposição | Rua Asfalto, Passeio Cimentado, Parede Cimentado, medidas 6; Usuário Não; Ponto Rua; observação do funcionário; Não cobrar |
| Transferência de HD | Possui HD Sim, CX Plástica, Habitado, Rede Não, Passeio, Ponto Rua, Usuário Não, Rua Asfalto 6x6, Parede Cimentado 6, Não cobrar (sem leitura) |
| Substituição de HD | retirada = leitura do funcionário; HD novo; instalação 0; Caixa plástica; Cavalete Parede externa; Local Parede; CX/tampa Plástica; lacre Sim; Habitado; Usuário Não; Ponto Rua; Não cobrar |
| Análise de consumo | HD do ACON; leitura; Ligada; Habitado; Usuário Não; Ponto Rua; obs "consumo normal" + texto do funcionário |

## Lista "SS de hoje" (despacho.json)
- Quando a Deyse manda o Excel de **Pendências**, ele é a verdade: o que está no arquivo fica/entra, o que não está sai
  (antes de tirar, ver se o funcionário já mandou retorno). Tirar também as que já têm retorno.
- Divisão: Isaque = Catolândia setores 1 e 2; Genildo = demais setores de Catolândia + Mozondó + Buriti Cortado;
  Ivo e Jânio Gualberto (mesma lista) = Baianópolis + São Marcos (setor 14) + Passagem de Pedra (16).
- Item: `[ss, servico, matricula, bairro, "lat,lng", loc]`. Serviços de escritório (cadastro técnico 622, análise 94) não entram.

## Rotina agendada
- Só uma por dia, às 18h (17h52 America/Bahia): "Painel EMBASA: SCI às 18h".

## Pendências em aberto (03/12/2026)
- Análise de consumo 1060037295: fazer com a Deyse (reclamação, leituras anteriores, norma comercial).
- Ligação nova / cadastro técnico 1059426744: foto da OS, HD, setor/quadra/lote; depois pôr a matrícula nova no mapa.
- Revisão 1060062247: encerrada por engano como NORMALIZADO; a Deyse vai resolver.
- Regras de 03/12 ainda não foram colocadas no texto da rotina das 18h (aguardando ok da Deyse).
