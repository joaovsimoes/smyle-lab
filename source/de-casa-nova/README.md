# De Casa Nova
Aplicação independente no Firebase Hosting de smyle-lab. O pipeline existente copia index.html para public/de-casa-nova.html. URL prevista: https://smyle-lab.web.app/de-casa-nova

## Configuração necessária no Firebase Console
- Authentication > Sign-in method: habilite E-mail/senha e Anônimo.
- Authentication > Users: crie a conta administrativa (ou use uma já cadastrada); copie seu UID.
- Firestore > Data: crie a coleção deCasaNovaAdmins, documento com o UID exato da conta e campo active (boolean) true. Não use senha no Firestore. Revogue o acesso alterando active para false ou excluindo o documento.
- Confirme que o deploy de firestore.rules teve sucesso; o pipeline original pode continuar mesmo se faltar permissão. Se falhar, publique o arquivo de regras completo do repositório no console, preservando as regras dos jogos.
- O app usa a configuração pública do Hosting (/__/firebase/init.json); se não estiver disponível, registre um app Web no projeto e configure o Hosting correspondente.
- A lista de presentes é pública; os nomes dos compradores ficam em coleção separada, legível somente pelo administrador. A compra é autodeclarada, sem integração com a loja.
- Teste cadastro, confirmação em dois navegadores, rejeição de duplicidade, reabertura e privacidade antes de divulgar.
