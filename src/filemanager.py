from pathlib import Path


def _get_project_root() -> Path:
    """
    Dynamically find the project root directory folder by checking the 'src' folder path.

    Returns:
        Path: Project root folder path.
    Raises:
        FileNotFoundError: Project root folder not found or src folder missing.
    """
    current = Path(__file__).resolve()
    for parent in current.parents:
        if (parent / 'src').exists():
            return parent
    raise FileNotFoundError('Project root folder not found - src folder missing')


ROOT_DIR = _get_project_root()

class FileManager:
    """
    Class for managing input and output file paths.
    """
    data = ROOT_DIR / 'data'
    test = ROOT_DIR / 'tests'


def _initialize_folders() -> None:
    """
    Initialize the folder structure of the project.
    """
    folder_structure = [
        FileManager.data,
        FileManager.test
    ]

    for folder in folder_structure:
        folder.mkdir(parents=True, exist_ok=True)

_initialize_folders()