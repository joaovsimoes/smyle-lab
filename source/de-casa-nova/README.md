# De Casa Nova
Aplicação independente no Firebase Hosting de smyle-lab. O pipeline existente copia index.html para public/decasanova.html (e mantém public/de-casa-nova.html como alias). URL oficial: https://www.smylelab.com.br/decasanova. Gestão: https://www.smylelab.com.br/decasanova#gestao. O portal raiz do Smyle Lab permanece separado.

## Configuração necessária no Firebase Console
- Authentication > Sign-in method: habilite E-mail/senha e Anônimo.
- Authentication > Users: crie uma conta administrativa com identificador interno `USUARIO@decasanova.example` (por exemplo, `joao.v.simoes@decasanova.example`) e senha forte definida por você. O usuário digita somente `joao.v.simoes` e a senha na página. Use de 2 a 40 caracteres ASCII: letras, números, ponto, hífen ou sublinhado; inicie com letra ou número. O login normaliza para minúsculas. Copie o UID da conta. Não utilize endereços reais para esse identificador. A recuperação de senha deve ser feita pelo administrador do Firebase Console, pois o domínio .example não recebe e-mail. Nenhuma senha padrão é criada. Se houver uma conta administrativa antiga com e-mail real, será necessário migrar seu identificador ou criar outra conta e autorizar seu UID.
- Firestore > Data: crie a coleção deCasaNovaAdmins, documento com o UID exato da conta e campo active (boolean) true. Não use senha no Firestore. Revogue o acesso alterando active para false ou excluindo o documento.
- Confirme que o deploy de firestore.rules teve sucesso; o pipeline original pode continuar mesmo se faltar permissão. Se falhar, publique o arquivo de regras completo do repositório no console, preservando as regras dos jogos.
- O app usa a configuração pública do Hosting (/__/firebase/init.json); se não estiver disponível, registre um app Web no projeto e configure o Hosting correspondente.
- A lista de presentes é pública; os nomes dos compradores ficam em coleção separada, legível somente pelo administrador. A compra é autodeclarada, sem integração com a loja.
- Teste cadastro, confirmação em dois navegadores, rejeição de duplicidade, reabertura e privacidade antes de divulgar.
