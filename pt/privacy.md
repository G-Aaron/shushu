# Política de Privacidade — 熟塾 (Shushu Soul)

**Data de vigência: 14 de dezembro de 2026 | Versão 1.1**

> Esta é uma tradução de cortesia. Em caso de conflito, prevalece a versão em chinês.

> Operadora: Renpeng Gao, desenvolvedor individual
> E-mail de contato: support@evokeself.com

Esta política se aplica à família de apps Shushu no iOS / iPadOS: 「熟塾·专业版」(`com.shushu.learn`), 「熟塾」 (Flagship, `com.shushu.cn.soul.learn`) e Shushu Soul internacional (`com.shushu.soul.learn`).

## I. Explicação em uma frase

**Seus dados de aprendizagem, por padrão, ficam apenas no seu dispositivo.** Somente quando você faz login e utiliza a IA na nuvem o conteúdo desta conversa é enviado ao provedor do modelo para gerar a resposta; não armazenamos o conteúdo do chat.

## II. Quais informações tratamos

| Categoria | Conteúdo específico | Finalidade | Sai do dispositivo |
|---|---|---|---|
| Dados de aprendizagem | Habilidades, cartões, registros de revisão, questões erradas, estatísticas | Oferecer as funções de aprendizagem e revisão | Por padrão, não; após ativar a sincronização do iCloud, são gravados no banco de dados privado do seu próprio iCloud |
| Conteúdo da conversa | Textos e imagens que você insere no chat, bem como os trechos de histórico necessários para compreender o contexto | Gerar respostas e criar cartões automaticamente | Apenas quando você faz login e usa a IA na nuvem, são enviados ao provedor do modelo; uma cópia permanece no dispositivo |
| Identificador de conta | Identificador anônimo de usuário retornado pelo Apple Sign In (sub), e-mail e nome que você aceitou compartilhar na janela de login da Apple, apelido opcional | Login, reconhecimento entre dispositivos, restauração de compras | Sim, armazenado em nossos servidores |
| Assinatura e pontos | Identificador de transação, status da assinatura, saldo de pontos | Oferecer os benefícios Pro e a cobrança | Sim, armazenado em nossos servidores; o pagamento é processado pela Apple e nós **não temos acesso** aos dados do seu cartão de pagamento |
| Permissões do dispositivo | Notificações, microfone, câmera, álbum de fotos, arquivos | Lembretes, entrada por voz, fotografia/importação de materiais | Lidas conforme a necessidade somente após sua autorização; o álbum original não é enviado |

**Não coletamos**: localização precisa, contatos, calendário, dados de saúde, identificador de publicidade (IDFA), informações biométricas. A versão atual **não integra nenhum SDK de publicidade**.

## III. Como a IA na nuvem trata suas conversas

1. Quando você envia uma mensagem, o App envia a **entrada desta vez** e o contexto necessário ao nosso servidor;
2. O servidor, com as credenciais do modelo, encaminha o conteúdo ao provedor do modelo (atualmente **DeepSeek**, com servidores na China continental), que gera a resposta;
3. Após o retorno da resposta, o servidor **não grava no banco de dados nem armazena o conteúdo da conversa**, registrando apenas a contagem de uso necessária (para débito de pontos e limitação de taxa);
4. O provedor do modelo trata o conteúdo recebido conforme sua própria política de privacidade; não podemos controlar o prazo de retenção dele, mas não lhe fornecemos o identificador da sua conta.

Se você não deseja que o conteúdo saia do dispositivo, pode: não fazer login, ou usar o modelo pequeno local/o modo tutor offline; nesse caso, a conversa ocorre inteiramente no próprio dispositivo.

## IV. Sincronização do iCloud (opcional, benefício Pro)

Após a ativação, os cartões, os registros de revisão e o arquivo da alma são gravados no **banco de dados privado da sua própria conta do iCloud** (CloudKit), hospedado pela Apple, ao qual não temos acesso de leitura. O iCloud na China continental é operado pela 云上贵州 (Yunshang Guizhou). Após desativar a sincronização, os dados permanecem apenas no dispositivo.

## V. Prazos de armazenamento

- Dados no dispositivo: até você excluir o App ou limpá-los manualmente;
- Dados da conta no servidor: até você cancelar a conta; após o cancelamento, são excluídos ou anonimizados em até 30 dias;
- Contagem de uso: mantida por 12 meses para conciliação e prevenção de riscos.

## VI. Menores de idade

- Este produto destina-se a estudantes com 12 anos ou mais; usuários menores de 14 anos devem utilizá-lo sob a orientação de um responsável;
- O aplicativo「熟塾·指导」é destinado a pais/professores; a versão do aluno não inclui chat aberto nem funções sociais;
- Não coletamos ativamente nomes reais, escolas ou endereços de menores. Os responsáveis podem nos contatar para excluir os dados correspondentes.

## VII. Seus direitos

| Direito | Como proceder |
|---|---|
| Consultar/corrigir | No App, em「Ajustes → 元灵 e 元力 → Minhas informações」, consultar e editar as memórias de fatos |
| Exportar | Ajustes → Dados e Privacidade → Exportar (JSON) |
| Excluir dados do dispositivo | Ajustes → Dados e Privacidade → Limpar, ou excluir o App |
| Excluir a conta | Ajustes → Conta e Plano → Excluir conta (exclusão no servidor + revogação da autorização da Apple; os dados de aprendizagem no dispositivo são mantidos e cabe a você decidir se os apaga) |
| Reclamação | Enviar e-mail para o endereço de contato acima; responderemos em até 15 dias úteis |

## VIII. Segurança

- Transmissão por HTTPS/TLS;
- Credenciais criptográficas do servidor (chaves do modelo) armazenadas com criptografia AES-256-GCM;
- O acesso ao banco de dados exige autorização e as operações de manutenção são registradas;
- Em caso de incidente de segurança de dados, informaremos você e reportaremos às autoridades reguladoras, conforme exigido por lei.

## IX. Atualizações da política

Alterações relevantes serão comunicadas por meio de aviso no App, e a data de vigência nesta página será atualizada. O uso continuado implica aceitação da política atualizada.

## X. Fale conosco

- E-mail: support@evokeself.com
