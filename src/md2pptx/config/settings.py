"""
Configuration settings loader and manager.
"""

from pathlib import Path
from typing import Optional, Dict, Any, List
import yaml
from pptx.util import Inches

from .defaults import DEFAULT_CONFIG, get_default_config
from ..utils.exceptions import ConfigurationError


class Settings:
    """
    Configuration management for md2pptx.

    Loads configuration from:
    1. Default configuration
    2. YAML config file (if provided)
    3. Can be overridden programmatically
    """

    def __init__(self, config_dict: Optional[Dict[str, Any]] = None):
        """
        Initialize settings.

        Args:
            config_dict: Optional configuration dictionary
        """
        # Start with defaults
        self._config = get_default_config()

        # Merge with provided config
        if config_dict:
            self._merge_config(config_dict)

        # Parse and validate configuration
        self._parse_config()

    def _merge_config(self, user_config: Dict[str, Any]) -> None:
        """Merge user configuration with defaults."""
        for key, value in user_config.items():
            if key in self._config and isinstance(self._config[key], dict) and isinstance(value, dict):
                # Merge nested dictionaries
                self._config[key].update(value)
            else:
                # Override top-level values
                self._config[key] = value

    def _parse_config(self) -> None:
        """Parse and validate configuration values."""
        # Slide dimensions
        self.slide_width = Inches(self._config.get('slide_width', 10))
        self.slide_height = Inches(self._config.get('slide_height', 7.5))

        # Theme settings
        self.themes = self._config.get('themes', ['modern'])
        if not isinstance(self.themes, list):
            self.themes = [self.themes]

        self.rotation_strategy = self._config.get('rotation_strategy', 'sequential')
        if self.rotation_strategy not in ['sequential', 'random', 'single']:
            raise ConfigurationError(
                f"Invalid rotation_strategy: {self.rotation_strategy}. "
                "Must be 'sequential', 'random', or 'single'"
            )

        # Parser settings
        self.parser_config = self._config.get('parser', {})

        # Output settings
        self.output_format = self._config.get('output_format', 'pptx')
        self.author = self._config.get('author', 'MD2PPTX Generator')
        self.company = self._config.get('company', '')

        # Advanced options
        self.preserve_aspect_ratio = self._config.get('preserve_aspect_ratio', True)
        self.bullet_char = self._config.get('bullet_char', '•')

    @classmethod
    def load(cls, config_path: Optional[str] = None) -> 'Settings':
        """
        Load settings from a YAML config file.

        Args:
            config_path: Path to YAML config file (optional)

        Returns:
            Settings instance

        Raises:
            ConfigurationError: If config file is invalid
        """
        config = get_default_config()

        if config_path:
            config_file = Path(config_path)

            if not config_file.exists():
                raise ConfigurationError(f"Config file not found: {config_path}")

            try:
                with open(config_file, 'r') as f:
                    user_config = yaml.safe_load(f)

                if user_config:
                    # Merge user config with defaults
                    for key, value in user_config.items():
                        if key in config and isinstance(config[key], dict) and isinstance(value, dict):
                            config[key].update(value)
                        else:
                            config[key] = value

            except yaml.YAMLError as e:
                raise ConfigurationError(f"Invalid YAML in config file: {str(e)}")
            except Exception as e:
                raise ConfigurationError(f"Failed to load config file: {str(e)}")

        return cls(config)

    @classmethod
    def from_dict(cls, config_dict: Dict[str, Any]) -> 'Settings':
        """
        Create settings from a dictionary.

        Args:
            config_dict: Configuration dictionary

        Returns:
            Settings instance
        """
        return cls(config_dict)

    def get(self, key: str, default: Any = None) -> Any:
        """
        Get a configuration value.

        Args:
            key: Configuration key
            default: Default value if key not found

        Returns:
            Configuration value
        """
        return self._config.get(key, default)

    def set(self, key: str, value: Any) -> None:
        """
        Set a configuration value.

        Args:
            key: Configuration key
            value: Value to set
        """
        self._config[key] = value
        self._parse_config()  # Re-parse to update properties

    def to_dict(self) -> Dict[str, Any]:
        """
        Get the full configuration as a dictionary.

        Returns:
            Configuration dictionary
        """
        return self._config.copy()

    def __repr__(self) -> str:
        return f"<Settings(themes={self.themes}, strategy='{self.rotation_strategy}')>"


def load_config(config_path: Optional[str] = None) -> Settings:
    """
    Convenience function to load configuration.

    Args:
        config_path: Path to YAML config file (optional)

    Returns:
        Settings instance
    """
    return Settings.load(config_path)
