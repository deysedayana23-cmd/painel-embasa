# Rotinas agendadas do Painel EMBASA (pedido da Deyse em 01/01/2027)

Ler também CLAUDE.md. Este repositório é público: nunca pôr aqui telefone, nome de cliente, CPF ou senha.

## Antes de começar (as duas rotinas)
- Usar o Chrome do notebook. Uma aba por sistema; não recarregar aba de SCI com trabalho aberto.
- O SCI precisa da VPN. Tela cinza ou ERR_NAME_NOT_RESOLVED = VPN caiu: FortiClient, clicar Conectar 2 vezes, nunca Desconectar. Nunca digitar senha: usar só a que o navegador já tem salva.
- Usar só o SCI logado como DEYSE. Aba em segundo plano fica lenta; não rodar duas telas pesadas ao mesmo tempo.
- Se algo não abrir, parar, não gravar lista pela metade e avisar a Deyse com uma frase dizendo o que faltou.

## Rotina das 6h: atualizar o painel (todo dia)
Só consulta o SCI e grava no painel. Não abre, não encerra e não altera SS.

1. **SS pendentes e cortes.** SCI, tela ACSS (Pendências de Atendimento), data de abertura desde 3 meses atrás, uma unidade por vez:
   São Desidério 50005465, Angico 88881387, Catolândia 88881388, Baianópolis 88881386. Ler TODAS as páginas e conferir o total com "N registro(s) encontrado(s)".
   Colunas: as de `SCI_COLUNAS` no index.html. Gravar com `sciEnviarLinhas(unidade, linhas, rótulo)` na aba do painel (modo gerente), cada unidade no nome dela.
   A lista tem de ser COMPLETA: a SS que não vier sai do painel. Total diferente do SCI ou lista vazia = não gravar e avisar.
   SS de Buriti Cortado que esteja na unidade São Desidério ou Baianópolis: incluir também no envio de Catolândia, que vai por último.
   Isso alimenta o botão de cortes (todos), o "SS de hoje" (só Carlito, Genildo, Ramon e Renato) e o "SS em aberto" da Deyse (todas as SS das 4 unidades).
2. **Inativas e cortadas.** SCI, tela AVAN (Consulta Avançada de Matrículas), situação da água Inativa e Cortada não revisada, todas as localidades,
   colunas de `INAT_COLUNAS`. Gravar com `sciEnviarLinhas("Inativas", linhas, rótulo)`. Conferir o total antes.
3. **Débitos dos cortes.** Para cada SS de corte por falta de pagamento e de revisão de corte em aberto, ler os débitos no SCI (CLI/DCLI) e
   acrescentar linha na aba DebitoMatricula no mesmo formato das linhas que já existem lá (ler o cabeçalho e uma linha recente antes). Uma linha nova por matrícula; vale a última.
   Nunca deixar SS de corte "ainda sem os dados". Manter o link do PDF da linha anterior só se as contas em aberto forem as mesmas.
   Corte sem nenhuma conta vencida: não encerrar; listar para a Deyse.
4. **Conferir.** Ler ImportSCIStatus: as 4 unidades e Inativas com a data de hoje e "ok". Abrir o painel e ver a data nos botões.
5. Relatório curto: totais por unidade, cortes, inativas, cortadas e o que não deu certo.

## Rotina das 7h30: serviços em aberto para quem tem Digiteam (segunda a sexta)
Têm Digiteam: Luzenildo, Joaquim, Francisco, Isaque, Jânio Gualberto e Ivo. Ivo só a partir de 05/01/2027. Feriado: não mandar.

1. Pegar as SS abertas da aba SSAbertas (atualizada às 6h). Se não for de hoje, atualizar antes pela parte 1 da rotina das 6h.
2. Tirar: as "Programada" (já estão no Digiteam), as que já têm retorno na EncerrarSS, as de escritório (tipos 34, 36 e 55, cadastro técnico 622 e análise de consumo)
   e os cortes que já têm o WhatsApp do cliente na TelefoneCliente (quem cobra é o escritório). Até 04/01/2027 não mandar nenhum corte por falta de pagamento.
3. Dividir: Francisco = ligação nova, transferência de hidrômetro, levantamento e rebaixamento de ramal de São Desidério;
   Luzenildo e Joaquim = o resto de São Desidério, a mesma lista para os dois; Isaque = Catolândia setores 1 e 2 (Cabeceira é do Genildo);
   Jânio Gualberto e Ivo = Baianópolis, São Marcos e Passagem de Pedra, a mesma lista para os dois.
4. Mandar a cada um, na conversa individual dele no WhatsApp da EMBASA, às 7h30. Nunca em grupo. Modelo:

   > Bom dia, [nome]! Estes são os serviços em aberto na sua área. Me responda com os números dos que você vai fazer hoje, que eu mando agora no seu Digiteam.
   >
   > 🔴 *Urgentes*
   > 1. Religação – SS 0000000000 – Rua X, nº, Bairro – vence hoje às 14h
   > *Outros serviços*
   > 2. Transferência de hidrômetro – SS 0000000000 – Rua Y, Bairro – aberta em 20/12

   Urgentes primeiro (vazamento, falta de água, religação, vencidas e as que vencem hoje), depois por bairro. Até 25 serviços com detalhe;
   o que passar disso vai resumido por tipo e quantidade, dizendo que pode pedir a lista. Não citar o nome da gerente nem dizer que foi ela quem pediu.
   Conferir o nome da conversa aberta antes de digitar. Mandar uma vez só por dia a cada um.
5. Até as 9h, olhar as respostas a cada 10 minutos. Serviço escolhido: no Digiteam, buscar a SS, arrastar até o funcionário, botão direito no nome, **Despachar**;
   depois responder que já está no Digiteam dele. Se dois escolherem a mesma SS, vale quem respondeu primeiro, e o outro é avisado.
   Despachar só o que a própria pessoa escolheu nessa conversa. Resposta confusa: perguntar o número. Nunca usar "Encerrar equipe".
6. Relatório curto: quem recebeu, quem respondeu, o que foi despachado e quem não respondeu.
