// Faz o app rodar fora do claude.ai.
//
// No ar, `window.claude` dá ao app um banco de documentos e chamadas ao Claude.
// Aqui, o mesmo contrato é atendido pelo localStorage, com a estante sorteada de
// livros.js. As funções de IA ficam desligadas: `use('sample')` falha, e o app
// esconde os botões que dependem dela.
(() => {
  if (window.claude) return;
  const CHAVE = 'blotts.demo';
  const ANO = new Date().getFullYear();

  const semente = () => {
    const docs = { 'config/meta': { metas: { [ANO]: 24 } } };
    window.LIVROS.forEach(({ ha, ...livro }, i) => {
      const lido = livro.status === 'lido';
      docs[`livros/d${String(i).padStart(3, '0')}`] = {
        ...livro,
        ano: lido ? ANO - ha : null,
        ordem: lido ? livro.ordem : null,
      };
    });
    return docs;
  };

  let docs;
  try { docs = JSON.parse(localStorage.getItem(CHAVE)); } catch { /* sem armazenamento */ }
  docs ||= semente();

  const ouvintes = new Set();
  const gravar = () => {
    try { localStorage.setItem(CHAVE, JSON.stringify(docs)); } catch { /* só em memória */ }
    ouvintes.forEach(f => f());
  };
  const ouvir = f => { ouvintes.add(f); queueMicrotask(f); return () => ouvintes.delete(f); };

  const db = {
    doc: caminho => ({
      set: async dados => { docs[caminho] = dados; gravar(); },
      delete: async () => { delete docs[caminho]; gravar(); },
      onSnapshot: f => ouvir(() => f({ exists: caminho in docs, data: () => docs[caminho] })),
    }),
    collection: nome => ({
      onSnapshot: f => ouvir(() => f({
        docs: Object.keys(docs).filter(c => c.startsWith(nome + '/'))
          .map(c => ({ id: c.slice(nome.length + 1), data: () => docs[c] })),
      })),
    }),
  };

  window.claude = {
    use: async recurso => {
      if (recurso === 'db') return db;
      throw new Error('Indisponível na demonstração');
    },
  };
})();
