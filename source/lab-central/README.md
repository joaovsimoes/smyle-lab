# Central Smyle Lab
- https://www.smylelab.com.br: autenticação Firebase e painel por perfil diretamente na raiz, sem extensão nem parâmetros. Todos os clientes usam o mesmo endereço de gestão; o perfil autenticado determina a lista. /gestao e /login redirecionam para a raiz.
- Administrador: UID ativo em deCasaNovaAdmins, conforme a configuração anterior. Clientes: contas Firebase criadas pelo administrador, perfil privado labClients.
- /lista/{slug}: página pública; reserva anônima em transação, nome reservado em documento privado.
- /decasanova: lista anterior preservada. Os jogos não são mais publicados; os dados históricos não são apagados.
- O cadastro cria a conta em uma instância Auth secundária sem encerrar a sessão do administrador. Para recuperar senha de conta interna .example, use o Firebase Console. Para clientes com e-mail real, use recuperação padrão.
- As coleções labClients e labEvents são novas e não migram nem apagam os presentes existentes. Testar com conta administrativa, dois clientes distintos e duas sessões concorrentes antes de divulgar.
