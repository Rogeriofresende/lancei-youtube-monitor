# 📺 Lancei Essa - Monitor Automático de Vídeos

[![Monitor Canal](https://github.com/SEU_USUARIO/lancei-youtube-monitor/actions/workflows/daily-check.yml/badge.svg)](https://github.com/SEU_USUARIO/lancei-youtube-monitor/actions/workflows/daily-check.yml)

Sistema automatizado para monitorar o canal [Lancei Essa](https://www.youtube.com/@Lanceiessa) no YouTube, detectando novos vídeos e mantendo histórico completo.

## 🚀 Funcionalidades

- ✅ **Extração automática diária** de todos os vídeos (1.342+)
- 🔍 **Detecção de novos conteúdos** comparando com histórico
- 📊 **Relatórios detalhados** com estatísticas
- 💾 **Backup automático** de dados históricos  
- 🔔 **Notificações via Issues** quando há novos vídeos
- 🤖 **100% automatizado** via GitHub Actions
- 📈 **Dados em JSON** otimizado para IA

## 📁 Estrutura do Projeto

```
lancei-youtube-monitor/
├── .github/
│   └── workflows/
│       └── daily-check.yml      # GitHub Actions workflow
├── scripts/
│   ├── extract_videos.py        # Extrator principal
│   └── compare_videos.py        # Comparador e gerador de relatórios
├── data/
│   ├── lancei_essa_videos.json  # Dados atuais
│   ├── previous.json            # Dados da última execução
│   ├── report.md               # Último relatório
│   └── backup_YYYYMMDD.json    # Backups diários
└── README.md                    # Este arquivo
```

## 🎯 Como Funciona

1. **GitHub Actions executa diariamente** às 9h (horário de Brasília)
2. **Script extrai todos os vídeos** usando `yt-dlp`
3. **Compara com extração anterior** para detectar novos vídeos
4. **Gera relatório detalhado** com estatísticas
5. **Cria Issue no GitHub** se houver vídeos novos
6. **Faz commit automático** dos dados atualizados

## 🔧 Configuração

### 1. Fork este repositório

```bash
# Clone seu fork
git clone https://github.com/SEU_USUARIO/lancei-youtube-monitor.git
cd lancei-youtube-monitor
```

### 2. Ative GitHub Actions

1. Vá em **Settings** → **Actions** → **General**
2. Em "Actions permissions", selecione **Allow all actions**
3. Em "Workflow permissions", marque **Read and write permissions**

### 3. Execute manualmente (primeira vez)

1. Vá na aba **Actions**
2. Clique em **Monitor Canal Lancei Essa**
3. Clique em **Run workflow** → **Run workflow**

## 📊 Dados Disponíveis

### Arquivo JSON Principal (`data/lancei_essa_videos.json`)

```json
{
  "metadata": {
    "channel": "Lancei Essa",
    "extracted_date": "2025-08-07",
    "total_videos": 1342
  },
  "statistics": {
    "total_videos": 471,
    "total_shorts": 871,
    "total_views": 235770
  },
  "videos": [
    {
      "id": "QjQFn4Lo04Q",
      "title": "Startups Irregulares Vão Ficar de Fora",
      "view_count": 0,
      "webpage_url": "https://www.youtube.com/watch?v=QjQFn4Lo04Q",
      "type": "video"
    }
  ]
}
```

## 🔔 Notificações

Quando novos vídeos são detectados:
- ✅ **Issue criada automaticamente** com detalhes
- 📋 **Relatório completo** em `data/report.md`
- 💾 **Dados atualizados** em `data/lancei_essa_videos.json`

## 🖥️ Uso Local

### Pré-requisitos

```bash
# Instalar yt-dlp
pip install yt-dlp

# Instalar Python 3.10+
python --version
```

### Executar scripts localmente

```bash
# Extrair vídeos
python scripts/extract_videos.py

# Comparar e gerar relatório
python scripts/compare_videos.py
```

## 📈 Estatísticas do Canal

- **Total de vídeos:** 1.342+
- **Vídeos longos:** 471
- **Shorts:** 871
- **Views totais:** 235.770+
- **Média de views:** 176 por vídeo

## 🤝 Contribuindo

1. Fork o projeto
2. Crie sua branch (`git checkout -b feature/MinhaFeature`)
3. Commit suas mudanças (`git commit -m 'Add: nova feature'`)
4. Push para a branch (`git push origin feature/MinhaFeature`)
5. Abra um Pull Request

## 📄 Licença

Este projeto é open source e está disponível sob a [MIT License](LICENSE).

## 🔗 Links Úteis

- [Canal Lancei Essa](https://www.youtube.com/@Lanceiessa)
- [Instagram @lanceiessa](https://instagram.com/lanceiessa)
- [TikTok @lanceiessa](https://tiktok.com/@lanceiessa)

## 🤖 Tecnologias Utilizadas

- **Python 3.10+** - Scripts de extração
- **yt-dlp** - Download de metadados do YouTube
- **GitHub Actions** - Automação CI/CD
- **JSON** - Formato de dados estruturados

---

💡 **Dica:** Use os dados JSON para alimentar IAs, criar dashboards, ou análises personalizadas!

🤖 Desenvolvido com Claude Code - Sistema de IA para automação