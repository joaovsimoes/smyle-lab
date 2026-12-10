# Smyle Lab

Plataforma de experiências interativas e jogos de aprendizagem.

## Jogos
- Fato ou Fake
- Qual é a Jogada?
- Desembaralha!
- Conecta Lab

## Publicação
Este projeto está preparado para Firebase Hosting.

### Deploy manual
```bash
npm install -g firebase-tools
firebase login
firebase use <PROJECT_ID>
firebase deploy --only hosting
```

### GitHub + Firebase
Depois de vincular o repositório ao Firebase Hosting, os deploys podem ser automatizados pela integração oficial do Firebase com GitHub Actions.

## Castro & Silveira

O endereço `/castroesilveira` é publicado neste Hosting por meio de `scripts/sync-castro-silveira.py`. O build busca a versão mais recente do site institucional e mantém a autenticação e o Firestore ligados ao projeto Firebase `castro-silveira`. Esta atualização sincroniza as melhorias de contraste, imagem de fundo e responsividade.

Atualização visual: hero institucional fotográfico escuro em tela cheia, sincronizado do Castro & Silveira.
