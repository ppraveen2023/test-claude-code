#!/usr/bin/env python3
"""
YouTube Transcript Extractor

This script extracts transcripts from YouTube videos with optional timestamp filtering.

Usage:
    python extract_youtube_transcript.py <video_url> [--start-time SECONDS] [--output FILE]

Examples:
    python extract_youtube_transcript.py "https://youtu.be/NHAzpG95ptI?t=2477"
    python extract_youtube_transcript.py "https://youtu.be/NHAzpG95ptI" --start-time 2477
    python extract_youtube_transcript.py "https://youtu.be/NHAzpG95ptI" --start-time 2477 --output transcript.txt
"""

import argparse
import re
import sys
from urllib.parse import urlparse, parse_qs
from youtube_transcript_api import YouTubeTranscriptApi


def extract_video_id(url):
    """
    Extract video ID from various YouTube URL formats.

    Supports:
    - https://www.youtube.com/watch?v=VIDEO_ID
    - https://youtu.be/VIDEO_ID
    - https://www.youtube.com/embed/VIDEO_ID
    """
    # Pattern for youtu.be short URLs
    short_pattern = r'youtu\.be/([a-zA-Z0-9_-]+)'
    short_match = re.search(short_pattern, url)
    if short_match:
        return short_match.group(1)

    # Pattern for standard YouTube URLs
    parsed_url = urlparse(url)
    if parsed_url.hostname in ['www.youtube.com', 'youtube.com']:
        if parsed_url.path == '/watch':
            query_params = parse_qs(parsed_url.query)
            return query_params.get('v', [None])[0]
        elif parsed_url.path.startswith('/embed/'):
            return parsed_url.path.split('/')[2]

    # If it's just a video ID
    if re.match(r'^[a-zA-Z0-9_-]{11}$', url):
        return url

    return None


def extract_timestamp_from_url(url):
    """Extract timestamp from URL parameter if present."""
    parsed_url = urlparse(url)
    query_params = parse_qs(parsed_url.query)

    # Check for 't' parameter
    t_param = query_params.get('t', [None])[0]
    if t_param:
        # Remove 's' suffix if present
        return int(t_param.rstrip('s'))

    return None


def format_time(seconds):
    """Convert seconds to HH:MM:SS format."""
    hours = int(seconds // 3600)
    minutes = int((seconds % 3600) // 60)
    secs = int(seconds % 60)

    if hours > 0:
        return f"{hours:02d}:{minutes:02d}:{secs:02d}"
    else:
        return f"{minutes:02d}:{secs:02d}"


def get_transcript(video_id, start_time=None):
    """
    Fetch transcript for a YouTube video.

    Args:
        video_id: YouTube video ID
        start_time: Optional starting timestamp in seconds

    Returns:
        List of transcript entries
    """
    try:
        # Create an instance of the API
        api = YouTubeTranscriptApi()

        # Get the list of available transcripts
        transcript_list = api.list(video_id)

        # Try to get English transcript first
        try:
            transcript = transcript_list.find_transcript(['en'])
        except:
            # Fall back to first available transcript (usually auto-generated)
            try:
                transcript = transcript_list.find_generated_transcript(['en'])
            except:
                # Just get any available transcript
                transcript = next(iter(transcript_list))

        transcript_data = transcript.fetch()

        # Filter by start time if provided
        if start_time is not None:
            transcript_data = [
                entry for entry in transcript_data
                if entry['start'] >= start_time
            ]

        return transcript_data

    except Exception as e:
        print(f"Error fetching transcript: {e}", file=sys.stderr)
        import traceback
        traceback.print_exc()
        return None


def format_transcript(transcript_data, include_timestamps=True):
    """
    Format transcript data into readable text.

    Args:
        transcript_data: List of transcript entries
        include_timestamps: Whether to include timestamps in output

    Returns:
        Formatted transcript string
    """
    if not transcript_data:
        return ""

    lines = []
    for entry in transcript_data:
        if include_timestamps:
            timestamp = format_time(entry['start'])
            lines.append(f"[{timestamp}] {entry['text']}")
        else:
            lines.append(entry['text'])

    return '\n'.join(lines)


def main():
    parser = argparse.ArgumentParser(
        description='Extract transcript from YouTube videos',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog=__doc__
    )

    parser.add_argument('url', help='YouTube video URL or video ID')
    parser.add_argument(
        '--start-time',
        type=int,
        help='Start time in seconds (overrides URL timestamp)'
    )
    parser.add_argument(
        '--no-timestamps',
        action='store_true',
        help='Exclude timestamps from output'
    )
    parser.add_argument(
        '--output',
        '-o',
        help='Output file path (if not specified, prints to stdout)'
    )

    args = parser.parse_args()

    # Extract video ID
    video_id = extract_video_id(args.url)
    if not video_id:
        print(f"Error: Could not extract video ID from URL: {args.url}", file=sys.stderr)
        sys.exit(1)

    print(f"Video ID: {video_id}", file=sys.stderr)

    # Determine start time
    start_time = args.start_time
    if start_time is None:
        # Try to extract from URL
        start_time = extract_timestamp_from_url(args.url)

    if start_time is not None:
        print(f"Starting from: {format_time(start_time)} ({start_time}s)", file=sys.stderr)

    # Fetch transcript
    print("Fetching transcript...", file=sys.stderr)
    transcript_data = get_transcript(video_id, start_time)

    if transcript_data is None:
        sys.exit(1)

    if not transcript_data:
        print("No transcript data found for the specified time range.", file=sys.stderr)
        sys.exit(1)

    # Format transcript
    formatted_transcript = format_transcript(
        transcript_data,
        include_timestamps=not args.no_timestamps
    )

    # Output
    if args.output:
        with open(args.output, 'w', encoding='utf-8') as f:
            f.write(formatted_transcript)
        print(f"\nTranscript saved to: {args.output}", file=sys.stderr)
    else:
        print("\n" + "="*80, file=sys.stderr)
        print("TRANSCRIPT", file=sys.stderr)
        print("="*80 + "\n", file=sys.stderr)
        print(formatted_transcript)


if __name__ == '__main__':
    main()
