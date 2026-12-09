import os


TEXT = "I asked my agent to delete the old backups, and it said 'done' in under a second. This morning it said 'done' again, about a file I never created.\n"


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    temporary_path = os.path.join(output_dir, "entry.txt.tmp")
    output_path = os.path.join(output_dir, "entry.txt")
    with open(temporary_path, "w", encoding="utf-8", newline="\n") as output:
        output.write(TEXT)
    os.chmod(temporary_path, 0o644)
    os.replace(temporary_path, output_path)


if __name__ == "__main__":
    main()
