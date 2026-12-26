# Auditoria de segurança — Trabalhos-do-Curso

Revisão complementar em 07/12/2026. O índice registra os 33 caminhos físicos do projeto fora de `.git`. Foram lidos 18 arquivos de texto, revisadas as cinco entradas de texto do ZIP em memória e registrados os tamanhos e hashes de 12 imagens e um cache Python. O próprio índice tem uma linha sem hash.

## Contexto e resultado

Site estático de duas páginas em HTML/CSS/JavaScript, sem backend, armazenamento, autenticação, chamadas de rede no formulário ou dependências de runtime. A entrada relevante são os campos locais de contato; o conteúdo é estático.

O código atual conserva as correções de privacidade e do fluxo de simulação. Os campos pessoais ficam fora dos dados serializáveis do formulário. O listener cancela a submissão do navegador, limpa os campos e exibe uma mensagem estática em `textContent`. Os três links externos que abrem nova aba têm `rel="noopener noreferrer"`. A revisão estática não encontrou novo CRITICAL ou HIGH no site ativo.

## Risco restante

- **HIGH condicional — entrega ZIP histórica.** Se o conteúdo extraído for hospedado e alguém preencher o formulário antigo, o navegador pode incluir dados pessoais na URL, no histórico, nos logs do servidor ou no cabeçalho `Referer`. Os três READMEs orientam a usar as páginas atuais, manter o pacote histórico fora da publicação e listar seu conteúdo sem extração. Os exemplos de servidor local agora vinculam sua porta ao endereço de loopback.
- **MEDIUM — arquivos servidos sem política de cabeçalhos:** o repositório não contém servidor/deploy, então CSP, `Referrer-Policy` e outros cabeçalhos dependem do host estático. O conteúdo atual não executa código recebido de usuários.
- **MEDIUM — workflow:** Actions do GitHub usam tags mutáveis. O CI não recebe permissões de escrita além de `contents: read`; as execuções de CI não foram iniciadas nesta auditoria.
- **LOW — documentação histórica.** As descrições antigas de eventos inline e as seções de testes dos READMEs diferem do código atual. O teste Python verifica atributos do HTML, e o teste Node simula o evento de submissão. A validação nativa e o anúncio de conclusão ainda dependem de verificação em navegador.

## Cobertura e limitações

O índice `docs/AUDIT_FILE_COVERAGE.tsv` inclui caminho, tamanho, SHA-256 e profundidade da revisão de cada arquivo. O ZIP contém os dois arquivos HTML, as duas folhas CSS e o JavaScript revisados, 12 imagens e três entradas de diretório. As imagens do pacote foram comparadas por hash com os arquivos da raiz. As permissões em `.claude/settings.local.json` foram lidas como configuração local.

Validação desta passagem limitada à revisão estática e à conferência de inventário e diff. Testes, navegador, build e CI ficam fora desta execução.
