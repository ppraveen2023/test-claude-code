# YouTube Transcript Extractor

A Python script to extract transcripts from YouTube videos with optional timestamp filtering.

## Features

- Extract full transcripts from any YouTube video
- Start extraction from a specific timestamp
- Support for various YouTube URL formats
- Automatic timestamp formatting (HH:MM:SS)
- Option to include or exclude timestamps in output
- Save to file or print to console

## Installation

Install the required dependencies:

```bash
pip install -r requirements.txt
```

Or install directly:

```bash
pip install youtube-transcript-api
```

## Usage

### Basic Usage

Extract the full transcript:
```bash
python extract_youtube_transcript.py "https://youtu.be/VIDEO_ID"
```

### Extract from Specific Timestamp

The script automatically detects timestamps in the URL:
```bash
python extract_youtube_transcript.py "https://youtu.be/NHAzpG95ptI?t=2477"
```

Or specify manually:
```bash
python extract_youtube_transcript.py "https://youtu.be/NHAzpG95ptI" --start-time 2477
```

### Save to File

```bash
python extract_youtube_transcript.py "https://youtu.be/VIDEO_ID" --output transcript.txt
```

### Without Timestamps

```bash
python extract_youtube_transcript.py "https://youtu.be/VIDEO_ID" --no-timestamps
```

## Supported URL Formats

The script supports various YouTube URL formats:

- `https://www.youtube.com/watch?v=VIDEO_ID`
- `https://youtu.be/VIDEO_ID`
- `https://www.youtube.com/embed/VIDEO_ID`
- `https://youtu.be/VIDEO_ID?t=2477` (with timestamp)
- Just the video ID: `VIDEO_ID`

## Command-Line Options

```
positional arguments:
  url                   YouTube video URL or video ID

optional arguments:
  -h, --help            Show help message and exit
  --start-time SECONDS  Start time in seconds (overrides URL timestamp)
  --no-timestamps       Exclude timestamps from output
  --output FILE, -o FILE
                        Output file path (if not specified, prints to stdout)
```

## Examples

### Example 1: Extract from timestamp with output file
```bash
python extract_youtube_transcript.py "https://youtu.be/NHAzpG95ptI?t=2477" -o transcript.txt
```

This will:
- Extract the transcript starting at 41:17 (2477 seconds)
- Include timestamps in the format `[MM:SS]` or `[HH:MM:SS]`
- Save to `transcript.txt`

### Example 2: Extract without timestamps
```bash
python extract_youtube_transcript.py "https://youtu.be/NHAzpG95ptI" --no-timestamps
```

This will:
- Extract the full transcript
- Display only the text without timestamps
- Print to console

### Example 3: Using video ID directly
```bash
python extract_youtube_transcript.py NHAzpG95ptI --start-time 2477
```

## Output Format

### With timestamps (default):
```
[41:17] So what we're going to do is...
[41:22] We'll start by implementing...
[41:28] And then we'll move on to...
```

### Without timestamps:
```
So what we're going to do is...
We'll start by implementing...
And then we'll move on to...
```

## Troubleshooting

### No transcript available
Some videos don't have transcripts available. The script will try to find:
1. Manual English transcripts
2. Auto-generated English transcripts
3. Any available transcript in any language

### Network/Proxy Issues
If you're behind a corporate firewall or proxy, you may need to configure proxy settings. See the [youtube-transcript-api documentation](https://github.com/jdepoix/youtube-transcript-api) for proxy configuration options.

### Rate Limiting
YouTube may rate-limit requests. If you're processing many videos, add delays between requests.

## Notes

- The script requires an active internet connection to fetch transcripts
- Transcripts are provided by YouTube and may not be available for all videos
- Accuracy depends on whether the transcript is manual or auto-generated
- The script does not download the actual video, only the transcript

## For Your Specific Request

For the video `https://youtu.be/NHAzpG95ptI?t=2477`:

```bash
python extract_youtube_transcript.py "https://youtu.be/NHAzpG95ptI?t=2477" -o transcript.txt
```

This will extract the transcript starting from 41:17 (2477 seconds) and save it to `transcript.txt`.
