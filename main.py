import os
import json
from datetime import datetime
from thread_formatter import strip_assistant_leadin_boilerplate
import glob

OUTPUT_DIR = "output_md"


def ensure_output_dir(directory):
    if not os.path.exists(directory):
        os.makedirs(directory)


def load_conversations(data_dir):
    conversation_files = []

    # Legacy single file
    legacy_file = os.path.join(data_dir, "conversations.json")
    if os.path.exists(legacy_file):
        conversation_files.append(legacy_file)

    # New multi-part files
    sharded_files = sorted(glob.glob(os.path.join(data_dir, "conversations-*.json")))
    conversation_files.extend(sharded_files)

    if not conversation_files:
        raise FileNotFoundError(
            f"No conversation files found in {data_dir}. "
            "Expected conversations.json or conversations-*.json"
        )

    all_conversations = []

    for file_path in conversation_files:
        print(f"Loading: {os.path.basename(file_path)}")
        with open(file_path, "r", encoding="utf-8") as f:
            data = json.load(f)
            if isinstance(data, list):
                all_conversations.extend(data)
            else:
                print(f"Skipping unexpected format in {file_path}")

    return all_conversations


def sanitize_filename(name):
    return "".join(c for c in name if c.isalnum() or c in " _-").rstrip()


def extract_strings(parts):
    strings = []
    for part in parts:
        if isinstance(part, str):
            strings.append(part)
        elif isinstance(part, list):
            strings.extend(extract_strings(part))
        # If it's a dict, skip it
    return strings


def format_thread(thread_data, thread_title):
    messages = []
    for node in thread_data.values():
        msg = node.get("message")
        if not msg:
            continue

        role = msg.get("author", {}).get("role")
        content = msg.get("content", {}).get("parts", [])
        if not content:
            continue

        string_parts = extract_strings(content)
        text = "\n".join(string_parts)
        timestamp = msg.get("create_time")

        if role == "user":
            messages.append({
                "role": "user",
                "text": text,
                "timestamp": timestamp,
            })
        elif role == "assistant":
            stripped_text = strip_assistant_leadin_boilerplate(text)
            if stripped_text.strip():
                messages.append({
                    "role": "assistant",
                    "text": stripped_text,
                    "timestamp": timestamp,
                })

    messages.sort(key=lambda m: m["timestamp"] or 0)

    def format_timestamp(ts):
        if ts is None:
            return "unknown"
        try:
            dt = datetime.fromtimestamp(ts)
            return dt.strftime("%Y-%m-%d %H:%M")
        except Exception:
            return "unknown"

    formatted_lines = []
    for m in messages:
        ts = format_timestamp(m["timestamp"])
        role = m["role"]
        text = m["text"]

        if role == "user":
            header = f"### 🧑 User — {ts}"
        else:
            header = f"### 🤖 Assistant — {ts}"

        formatted_lines.append(f"{header}\n^\n{text}\n\n---\n")

    latest_timestamp = None
    valid_timestamps = [m["timestamp"] for m in messages if m["timestamp"] is not None]
    if valid_timestamps:
        latest_timestamp = max(valid_timestamps)

    return f"# {thread_title}\n\n" + "\n".join(formatted_lines), latest_timestamp


def write_thread_to_file(title, content, latest_timestamp=None):
    filename = sanitize_filename(title)[:50] + ".md"
    path = os.path.join(OUTPUT_DIR, filename)
    with open(path, "w", encoding="utf-8") as f:
        f.write(content)

    if latest_timestamp is not None:
        os.utime(path, (latest_timestamp, latest_timestamp))


def main():
    ensure_output_dir(OUTPUT_DIR)
    conversations = load_conversations("data")
    print(f"Loaded conversations: {len(conversations)}")

    for conv in conversations:
        thread_data = conv.get("mapping", {})
        title = conv.get("title", "Untitled")
        print(f"Formatting thread: {title}")
        formatted, latest_timestamp = format_thread(thread_data, title)
        write_thread_to_file(title, formatted, latest_timestamp)
        print(f"Exported: {title}")


if __name__ == "__main__":
    main()