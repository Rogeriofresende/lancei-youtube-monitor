#!/usr/bin/env python3
"""
Extrator de vídeos do canal Lancei Essa
GitHub Actions - Execução automática
"""

import json
import subprocess
import datetime
import os
from pathlib import Path

def extract_all_videos():
    """Extrai todos os vídeos do canal usando yt-dlp"""
    
    print("🔍 Iniciando extração do canal Lancei Essa...")
    
    # Executar yt-dlp
    cmd = [
        'yt-dlp',
        '--flat-playlist',
        'https://www.youtube.com/@Lanceiessa',
        '--dump-json',
        '--no-warnings'
    ]
    
    try:
        result = subprocess.run(cmd, capture_output=True, text=True, check=False)
        lines = result.stdout.strip().split('\n')
        
        videos = []
        for line in lines:
            if line.strip():
                try:
                    video_data = json.loads(line)
                    videos.append(video_data)
                except json.JSONDecodeError:
                    continue
        
        print(f"✅ {len(videos)} vídeos extraídos")
        return videos
    
    except Exception as e:
        print(f"❌ Erro na extração: {e}")
        return []

def process_videos(raw_videos):
    """Processa e estrutura os dados dos vídeos"""
    
    processed = []
    total_views = 0
    video_count = 0
    short_count = 0
    
    for item in raw_videos:
        # Determinar tipo
        video_type = "short" if "/shorts/" in item.get('webpage_url', '') else "video"
        
        if video_type == "video":
            video_count += 1
        else:
            short_count += 1
        
        # Processar data
        upload_date = item.get('upload_date', '')
        if upload_date and len(upload_date) >= 8:
            formatted_date = f"{upload_date[:4]}-{upload_date[4:6]}-{upload_date[6:8]}"
        else:
            formatted_date = datetime.datetime.now().strftime("%Y-%m-%d")
        
        # Views
        view_count = item.get('view_count') or 0
        total_views += view_count
        
        # Descrição
        description = str(item.get('description', ''))[:200]
        if len(description) == 200:
            description += "..."
        
        video_data = {
            "id": item.get('id', ''),
            "title": item.get('title', ''),
            "upload_date": formatted_date,
            "view_count": view_count,
            "duration": item.get('duration') or 0,
            "webpage_url": item.get('webpage_url', ''),
            "description": description,
            "type": video_type
        }
        
        processed.append(video_data)
    
    # Ordenar por data
    processed.sort(key=lambda x: x['upload_date'], reverse=True)
    
    return {
        "metadata": {
            "channel": "Lancei Essa",
            "channel_url": "https://www.youtube.com/@Lanceiessa",
            "extracted_date": datetime.datetime.now().strftime("%Y-%m-%d"),
            "extracted_time": datetime.datetime.now().strftime("%H:%M:%S"),
            "total_videos": len(processed),
            "extraction_method": "GitHub Actions + yt-dlp"
        },
        "statistics": {
            "total_videos": video_count,
            "total_shorts": short_count,
            "total_views": total_views,
            "average_views": round(total_views / len(processed)) if processed else 0
        },
        "videos": processed
    }

def main():
    """Função principal"""
    
    # Criar diretório data se não existir
    Path("data").mkdir(exist_ok=True)
    
    # Extrair vídeos
    raw_videos = extract_all_videos()
    
    if not raw_videos:
        print("❌ Nenhum vídeo extraído")
        exit(1)
    
    # Processar dados
    structured_data = process_videos(raw_videos)
    
    # Salvar arquivo principal
    output_file = "data/lancei_essa_videos.json"
    with open(output_file, 'w', encoding='utf-8') as f:
        json.dump(structured_data, f, indent=2, ensure_ascii=False)
    
    print(f"💾 Arquivo salvo: {output_file}")
    print(f"📊 Total: {structured_data['metadata']['total_videos']} vídeos")
    print(f"🎬 Vídeos longos: {structured_data['statistics']['total_videos']}")
    print(f"📱 Shorts: {structured_data['statistics']['total_shorts']}")
    print(f"👀 Views totais: {structured_data['statistics']['total_views']:,}")
    
    # Salvar arquivo com data
    date_str = datetime.datetime.now().strftime("%Y%m%d")
    backup_file = f"data/backup_{date_str}.json"
    with open(backup_file, 'w', encoding='utf-8') as f:
        json.dump(structured_data, f, indent=2, ensure_ascii=False)
    
    print(f"💾 Backup criado: {backup_file}")

if __name__ == "__main__":
    main()