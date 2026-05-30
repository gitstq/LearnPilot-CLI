"""
Internationalization (i18n) module for LearnPilot CLI.

Supports Chinese (zh), English (en), and Japanese (ja) translations
using a dictionary-based approach.
"""

from typing import Any, Optional


# Translation dictionaries
_TRANSLATIONS: dict[str, dict[str, str]] = {
    "zh": {
        # General messages
        "msg.no_courses": "没有可用的课程",
        "msg.no_selection": "未选择课程",
        "msg.course_not_found": "未找到课程: {id}",
        "msg.chapter_not_found": "未找到章节: {id}",
        "msg.no_challenges": "没有符合条件的挑战",
        "msg.not_started": "尚未开始学习",
        "msg.skipped": "已跳过",
        "msg.no_hints": "没有可用的提示",
        "msg.no_solution": "没有可用的参考答案",
        "msg.unsupported_format": "不支持的格式: {fmt}",
        "msg.exported_to": "已导出到: {path}",
        "msg.config_reset": "配置已重置为默认值",
        "msg.timeout": "执行超时 ({seconds}秒)",
        "msg.max_attempts": "已达到最大尝试次数 ({max}次)",
        "msg.try_again": "验证未通过，请再试一次",

        # Success messages
        "msg.exercise_complete": "练习完成!",
        "msg.mastered": "已掌握! (首次尝试通过)",
        "msg.chapter_complete": "章节 '{title}' 完成!",
        "msg.course_complete": "课程 '{title}' 完成!",
        "msg.random_challenge": "随机挑战模式",

        # Prompts
        "prompt.select_course": "请输入课程ID: ",
        "prompt.enter_code": "请输入代码 (空行结束, 输入 run 执行):",

        # Table headers
        "table.id": "ID",
        "table.title": "标题",
        "table.language": "语言",
        "table.difficulty": "难度",
        "table.chapters": "章节数",
        "table.course": "课程",
        "table.progress": "进度",
        "table.mastery": "掌握度",
        "table.status": "状态",

        # Status
        "status.not_started": "未开始",
        "status.in_progress": "进行中",
        "status.completed": "已完成",

        # Headers
        "header.learning_progress": "学习进度",
        "header.stats_dashboard": "学习统计仪表盘",

        # Stats
        "stats.courses_started": "已开始课程",
        "stats.exercises_completed": "已完成练习",
        "stats.exercises_mastered": "已掌握练习",
        "stats.total_attempts": "总尝试次数",
        "stats.total_time": "总学习时间",
        "stats.streak": "连续学习",
        "stats.days": "天",
        "stats.recent_activity": "最近7天活动",
    },
    "en": {
        # General messages
        "msg.no_courses": "No courses available",
        "msg.no_selection": "No course selected",
        "msg.course_not_found": "Course not found: {id}",
        "msg.chapter_not_found": "Chapter not found: {id}",
        "msg.no_challenges": "No challenges match the criteria",
        "msg.not_started": "Not started yet",
        "msg.skipped": "Skipped",
        "msg.no_hints": "No hints available",
        "msg.no_solution": "No solution available",
        "msg.unsupported_format": "Unsupported format: {fmt}",
        "msg.exported_to": "Exported to: {path}",
        "msg.config_reset": "Configuration reset to defaults",
        "msg.timeout": "Execution timed out ({seconds}s)",
        "msg.max_attempts": "Maximum attempts reached ({max})",
        "msg.try_again": "Validation failed, please try again",

        # Success messages
        "msg.exercise_complete": "Exercise complete!",
        "msg.mastered": "Mastered! (First attempt success)",
        "msg.chapter_complete": "Chapter '{title}' complete!",
        "msg.course_complete": "Course '{title}' complete!",
        "msg.random_challenge": "Random Challenge Mode",

        # Prompts
        "prompt.select_course": "Enter course ID: ",
        "prompt.enter_code": "Enter code (empty line to finish, type 'run' to execute):",

        # Table headers
        "table.id": "ID",
        "table.title": "Title",
        "table.language": "Language",
        "table.difficulty": "Difficulty",
        "table.chapters": "Chapters",
        "table.course": "Course",
        "table.progress": "Progress",
        "table.mastery": "Mastery",
        "table.status": "Status",

        # Status
        "status.not_started": "Not Started",
        "status.in_progress": "In Progress",
        "status.completed": "Completed",

        # Headers
        "header.learning_progress": "Learning Progress",
        "header.stats_dashboard": "Statistics Dashboard",

        # Stats
        "stats.courses_started": "Courses Started",
        "stats.exercises_completed": "Exercises Completed",
        "stats.exercises_mastered": "Exercises Mastered",
        "stats.total_attempts": "Total Attempts",
        "stats.total_time": "Total Time",
        "stats.streak": "Streak",
        "stats.days": "days",
        "stats.recent_activity": "Recent Activity (7 days)",
    },
    "ja": {
        # General messages
        "msg.no_courses": "利用可能なコースがありません",
        "msg.no_selection": "コースが選択されていません",
        "msg.course_not_found": "コースが見つかりません: {id}",
        "msg.chapter_not_found": "チャプターが見つかりません: {id}",
        "msg.no_challenges": "条件に一致するチャレンジがありません",
        "msg.not_started": "まだ開始していません",
        "msg.skipped": "スキップしました",
        "msg.no_hints": "ヒントがありません",
        "msg.no_solution": "解答がありません",
        "msg.unsupported_format": "サポートされていない形式: {fmt}",
        "msg.exported_to": "エクスポート先: {path}",
        "msg.config_reset": "設定をデフォルトにリセットしました",
        "msg.timeout": "実行タイムアウト ({seconds}秒)",
        "msg.max_attempts": "最大試行回数に達しました ({max}回)",
        "msg.try_again": "検証に失敗しました。もう一度お試しください",

        # Success messages
        "msg.exercise_complete": "演習完了!",
        "msg.mastered": "マスター! (初回成功)",
        "msg.chapter_complete": "チャプター '{title}' 完了!",
        "msg.course_complete": "コース '{title}' 完了!",
        "msg.random_challenge": "ランダムチャレンジモード",

        # Prompts
        "prompt.select_course": "コースIDを入力してください: ",
        "prompt.enter_code": "コードを入力 (空行で終了, 'run'で実行):",

        # Table headers
        "table.id": "ID",
        "table.title": "タイトル",
        "table.language": "言語",
        "table.difficulty": "難易度",
        "table.chapters": "チャプター数",
        "table.course": "コース",
        "table.progress": "進捗",
        "table.mastery": "習熟度",
        "table.status": "状態",

        # Status
        "status.not_started": "未開始",
        "status.in_progress": "進行中",
        "status.completed": "完了",

        # Headers
        "header.learning_progress": "学習進捗",
        "header.stats_dashboard": "統計ダッシュボード",

        # Stats
        "stats.courses_started": "開始コース数",
        "stats.exercises_completed": "完了演習数",
        "stats.exercises_mastered": "マスター演習数",
        "stats.total_attempts": "総試行回数",
        "stats.total_time": "総学習時間",
        "stats.streak": "連続学習",
        "stats.days": "日",
        "stats.recent_activity": "過去7日間の活動",
    },
}

# Supported languages
SUPPORTED_LANGUAGES = ["zh", "en", "ja"]


class I18n:
    """
    Internationalization manager.

    Provides translation lookup with fallback to the default language
    and support for parameterized strings.
    """

    DEFAULT_LANGUAGE = "zh"

    def __init__(self, language: str = "zh") -> None:
        """
        Initialize the i18n manager.

        Args:
            language: Language code (zh, en, ja).
        """
        self.language = self._validate_language(language)
        self._translations = _TRANSLATIONS

    def _validate_language(self, language: str) -> str:
        """
        Validate and normalize a language code.

        Args:
            language: Language code to validate.

        Returns:
            Validated language code, or default if invalid.
        """
        if language in SUPPORTED_LANGUAGES:
            return language
        return self.DEFAULT_LANGUAGE

    def t(self, key: str, **kwargs: Any) -> str:
        """
        Translate a key with optional parameter substitution.

        Falls back to the default language if the key is not found
        in the current language, and returns the key itself if not
        found in any language.

        Args:
            key: Translation key.
            **kwargs: Parameters for string formatting.

        Returns:
            Translated string.
        """
        # Try current language first
        translation = self._translations.get(self.language, {}).get(key)

        # Fall back to default language
        if translation is None and self.language != self.DEFAULT_LANGUAGE:
            translation = self._translations.get(
                self.DEFAULT_LANGUAGE, {}
            ).get(key)

        # Fall back to English
        if translation is None and self.DEFAULT_LANGUAGE != "en":
            translation = self._translations.get("en", {}).get(key)

        # Return key if no translation found
        if translation is None:
            return key

        # Apply parameter substitution
        if kwargs:
            try:
                translation = translation.format(**kwargs)
            except (KeyError, IndexError):
                pass

        return translation

    def set_language(self, language: str) -> None:
        """
        Change the current language.

        Args:
            language: Language code (zh, en, ja).
        """
        self.language = self._validate_language(language)

    def get_language(self) -> str:
        """Get the current language code."""
        return self.language

    def available_languages(self) -> list[str]:
        """Get list of supported language codes."""
        return list(SUPPORTED_LANGUAGES)

    def language_name(self, code: str) -> str:
        """
        Get the display name for a language code.

        Args:
            code: Language code.

        Returns:
            Display name of the language.
        """
        names = {
            "zh": "中文",
            "en": "English",
            "ja": "日本語",
        }
        return names.get(code, code)

    def add_translation(
        self,
        language: str,
        key: str,
        value: str,
    ) -> None:
        """
        Add or update a translation at runtime.

        Args:
            language: Language code.
            key: Translation key.
            value: Translation value.
        """
        if language not in self._translations:
            self._translations[language] = {}
        self._translations[language][key] = value
