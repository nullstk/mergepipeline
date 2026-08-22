"""Minimal example for MergePipeline."""

from mergepipeline import mergepipeline


def main():
 runner = mergepipeline({"name": "MergePipeline", "dry_run": False})
 result = runner.execute()
 print(result)


if __name__ == "__main__":
 main()