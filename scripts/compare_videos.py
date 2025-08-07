#!/usr/bin/env python3
"""
Comparador de vídeos - Detecta novos conteúdos
"""

import json
import os
from datetime import datetime
from pathlib import Path

def load_previous_data():
    """Carrega dados da extração anterior"""
    
    previous_file = "data/previous.json"
    
    if os.path.exists(previous_file):
        with open(previous_file, 'r', encoding='utf-8') as f:
            return json.load(f)
    
    return None

def compare_videos():
    """Compara extração atual com anterior"""
    
    # Carregar dados atuais
    with open("data/lancei_essa_videos.json", 'r', encoding='utf-8') as f:
        current = json.load(f)
    
    # Carregar dados anteriores
    previous = load_previous_data()
    
    if not previous:
        print("📋 Primeira execução - não há dados anteriores para comparar")
        # Salvar como previous para próxima execução
        with open("data/previous.json", 'w', encoding='utf-8') as f:
            json.dump(current, f, indent=2, ensure_ascii=False)
        return create_report(current, [], True)
    
    # Comparar
    current_ids = {v['id'] for v in current['videos']}
    previous_ids = {v['id'] for v in previous['videos']}
    
    new_video_ids = current_ids - previous_ids
    
    new_videos = [v for v in current['videos'] if v['id'] in new_video_ids]
    
    print(f"🆕 {len(new_videos)} novos vídeos detectados!")
    
    # Atualizar previous.json
    with open("data/previous.json", 'w', encoding='utf-8') as f:
        json.dump(current, f, indent=2, ensure_ascii=False)
    
    return create_report(current, new_videos, False)

def create_report(current_data, new_videos, is_first_run):
    """Cria relatório detalhado"""
    
    report_lines = []
    
    report_lines.append("# 📺 Relatório - Canal Lancei Essa")
    report_lines.append(f"\n**Data:** {datetime.now().strftime('%d/%m/%Y %H:%M')}")
    report_lines.append(f"**Canal:** [Lancei Essa](https://www.youtube.com/@Lanceiessa)")
    
    # Estatísticas gerais
    stats = current_data['statistics']
    report_lines.append("\n## 📊 Estatísticas Gerais")
    report_lines.append(f"- **Total de vídeos:** {current_data['metadata']['total_videos']}")
    report_lines.append(f"- **Vídeos longos:** {stats['total_videos']}")
    report_lines.append(f"- **Shorts:** {stats['total_shorts']}")
    report_lines.append(f"- **Views totais:** {stats['total_views']:,}")
    report_lines.append(f"- **Média de views:** {stats['average_views']}")
    
    if is_first_run:
        report_lines.append("\n## ℹ️ Primeira Execução")
        report_lines.append("Este é o primeiro monitoramento. Os próximos relatórios mostrarão novos vídeos.")
        
        # Top 5 vídeos mais recentes
        report_lines.append("\n## 🎬 5 Vídeos Mais Recentes")
        for i, video in enumerate(current_data['videos'][:5], 1):
            report_lines.append(f"\n### {i}. {video['title']}")
            report_lines.append(f"- **Views:** {video['view_count']:,}")
            report_lines.append(f"- **Tipo:** {video['type']}")
            report_lines.append(f"- **Link:** {video['webpage_url']}")
    else:
        if new_videos:
            report_lines.append(f"\n## 🆕 Novos Vídeos Detectados ({len(new_videos)})")
            
            for i, video in enumerate(new_videos, 1):
                report_lines.append(f"\n### {i}. {video['title']}")
                report_lines.append(f"- **Views:** {video['view_count']:,}")
                report_lines.append(f"- **Tipo:** {video['type']}")
                report_lines.append(f"- **Data:** {video['upload_date']}")
                report_lines.append(f"- **Link:** {video['webpage_url']}")
                if video['description']:
                    report_lines.append(f"- **Descrição:** {video['description'][:100]}...")
        else:
            report_lines.append("\n## ✅ Status")
            report_lines.append("Nenhum vídeo novo desde a última verificação.")
    
    # Top 5 mais populares
    top_videos = sorted(current_data['videos'], key=lambda x: x['view_count'], reverse=True)[:5]
    report_lines.append("\n## 🏆 Top 5 Vídeos Mais Populares")
    for i, video in enumerate(top_videos, 1):
        report_lines.append(f"{i}. **{video['title']}** - {video['view_count']:,} views")
    
    # Salvar relatório
    report = "\n".join(report_lines)
    
    with open("data/report.txt", 'w', encoding='utf-8') as f:
        f.write(report)
    
    with open("data/report.md", 'w', encoding='utf-8') as f:
        f.write(report)
    
    print("📄 Relatório criado: data/report.md")
    
    # Definir outputs para GitHub Actions
    if 'GITHUB_OUTPUT' in os.environ:
        with open(os.environ['GITHUB_OUTPUT'], 'a') as f:
            f.write(f"has_changes={'true' if new_videos or is_first_run else 'false'}\n")
            f.write(f"new_videos_count={len(new_videos)}\n")
    
    # Definir variável de ambiente
    if new_videos:
        os.environ['NEW_VIDEOS_COUNT'] = str(len(new_videos))
    
    return len(new_videos)

def main():
    """Função principal"""
    
    new_count = compare_videos()
    
    if new_count > 0:
        print(f"🎉 {new_count} novos vídeos encontrados!")
        exit(0)
    else:
        print("📊 Nenhum vídeo novo")
        exit(0)

if __name__ == "__main__":
    main()