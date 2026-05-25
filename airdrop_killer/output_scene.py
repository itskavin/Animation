from pathlib import Path
import shutil

from manim import Scene, config


PROJECT_DIR = Path(__file__).parent
config.media_dir = str(PROJECT_DIR / "media")


class OutputScene(Scene):
    def render(self, preview: bool = False) -> bool:
        rerun_required = super().render(preview=preview)

        movie_path = getattr(self.renderer.file_writer, "movie_file_path", None)
        if movie_path:
            source = Path(movie_path)
            if source.exists() and source.suffix.lower() == ".mp4":
                output_dir = Path(__file__).parent / "output"
                output_dir.mkdir(parents=True, exist_ok=True)

                target = output_dir / source.name
                if target.exists():
                    target.unlink()

                shutil.move(str(source), str(target))

        return rerun_required
