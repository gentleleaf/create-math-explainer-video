#!/usr/bin/env python3
import argparse, hashlib, json, os, subprocess, time

def run(cmd, retries=1):
    for attempt in range(retries):
        try:
            subprocess.run(cmd, check=True)
            return
        except subprocess.CalledProcessError:
            if attempt + 1 == retries:
                raise
            time.sleep(2)

def duration(path, ffprobe):
    return float(subprocess.check_output([
        ffprobe, '-v', 'error', '-show_entries', 'format=duration',
        '-of', 'default=nw=1:nk=1', path
    ]).decode().strip())

def main():
    p = argparse.ArgumentParser(description='Generate cached per-segment Edge TTS narration and timing JSON.')
    p.add_argument('segments_json', help='JSON array of narration strings')
    p.add_argument('output_dir')
    p.add_argument('--edge-tts', default='edge-tts')
    p.add_argument('--ffmpeg', default='ffmpeg')
    p.add_argument('--ffprobe', default='ffprobe')
    p.add_argument('--voice', default='zh-CN-XiaoxiaoNeural')
    p.add_argument('--rate', default='-5%')
    p.add_argument('--pitch', default='-2Hz')
    p.add_argument('--gap', type=float, default=.7)
    args = p.parse_args()

    with open(args.segments_json, encoding='utf-8') as f:
        segments = json.load(f)
    if not isinstance(segments, list) or not all(isinstance(x, str) and x.strip() for x in segments):
        raise ValueError('segments_json must contain a non-empty JSON array of strings')
    os.makedirs(args.output_dir, exist_ok=True)

    clips, durations = [], []
    for i, text in enumerate(segments):
        mp3 = os.path.join(args.output_dir, f'voice_{i}.mp3')
        wav = os.path.join(args.output_dir, f'voice_{i}.wav')
        meta = os.path.join(args.output_dir, f'voice_{i}.meta.json')
        fingerprint = hashlib.sha256(json.dumps({
            'text': text, 'voice': args.voice, 'rate': args.rate, 'pitch': args.pitch
        }, ensure_ascii=False, sort_keys=True).encode('utf-8')).hexdigest()
        cached_fingerprint = None
        if os.path.exists(meta):
            try:
                with open(meta, encoding='utf-8') as source:
                    cached_fingerprint = json.load(source).get('fingerprint')
            except (OSError, ValueError, AttributeError):
                cached_fingerprint = None
        if not os.path.exists(wav) or cached_fingerprint != fingerprint:
            run([args.edge_tts, '--voice', args.voice, f'--rate={args.rate}', f'--pitch={args.pitch}',
                 '--text', text, '--write-media', mp3], retries=3)
            run([args.ffmpeg, '-hide_banner', '-loglevel', 'error', '-y', '-i', mp3,
                 '-ar', '48000', '-ac', '1', '-c:a', 'pcm_s16le', wav])
            with open(meta, 'w', encoding='utf-8') as target:
                json.dump({'fingerprint': fingerprint}, target)
        clips.append(wav)
        durations.append(duration(wav, args.ffprobe))

    silence = os.path.join(args.output_dir, 'silence.wav')
    run([args.ffmpeg, '-hide_banner', '-loglevel', 'error', '-y', '-f', 'lavfi',
         '-i', 'anullsrc=r=48000:cl=mono', '-t', str(args.gap), '-c:a', 'pcm_s16le', silence])
    concat = os.path.join(args.output_dir, 'concat.txt')
    with open(concat, 'w', encoding='utf-8') as f:
        for i, clip in enumerate(clips):
            f.write(f"file '{os.path.abspath(clip)}'\n")
            if i < len(clips) - 1:
                f.write(f"file '{os.path.abspath(silence)}'\n")
    narration = os.path.join(args.output_dir, 'narration.wav')
    run([args.ffmpeg, '-hide_banner', '-loglevel', 'error', '-y', '-f', 'concat',
         '-safe', '0', '-i', concat, '-c', 'copy', narration])

    starts, cursor = [], 1.0
    for d in durations:
        starts.append(cursor)
        cursor += d + args.gap
    result = {'voice': args.voice, 'gap': args.gap, 'starts': starts,
              'durations': durations, 'total': cursor + 1.5, 'audio': narration}
    timing_path = os.path.join(args.output_dir, 'timing.json')
    with open(timing_path, 'w', encoding='utf-8') as f:
        json.dump(result, f, ensure_ascii=False, indent=2)
    print(json.dumps(result, ensure_ascii=False))

if __name__ == '__main__':
    main()
