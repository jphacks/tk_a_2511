from copy import deepcopy
from typing import Any, Dict

# Structured option data that mirrors the hierarchy described in the design diagram.
SELECTION_DATA: Dict[str, Any] = {
    "skills": {
        "programming_languages": {
            "label": "プログラミング言語",
            "items": [
                {
                    "name": "Python",
                    "fields": [
                        {"key": "level", "label": "レベル", "type": "select", "options": ["入門", "初級", "中級", "上級", "エキスパート"]},
                        {"key": "experience_years", "label": "経験年数", "type": "select", "options": ["0-1年", "1-2年", "3-4年", "5年以上"]},
                        {"key": "can_teach", "label": "教えられるか", "type": "select", "options": ["はい", "いいえ"]},
                        {"key": "tags", "label": "タグ", "type": "multiselect", "options": ["機械学習", "バックエンド", "データ分析", "自動化"]}
                    ]
                },
                {
                    "name": "JavaScript",
                    "fields": [
                        {"key": "level", "label": "レベル", "type": "select", "options": ["入門", "初級", "中級", "上級", "エキスパート"]},
                        {"key": "experience_years", "label": "経験年数", "type": "select", "options": ["0-1年", "1-2年", "3-4年", "5年以上"]},
                        {"key": "can_teach", "label": "教えられるか", "type": "select", "options": ["はい", "いいえ"]},
                        {"key": "tags", "label": "タグ", "type": "multiselect", "options": ["フロントエンド", "バックエンド", "UI/UX", "SPA"]}
                    ]
                },
                {
                    "name": "C++",
                    "fields": [
                        {"key": "level", "label": "レベル", "type": "select", "options": ["入門", "初級", "中級", "上級", "エキスパート"]},
                        {"key": "experience_years", "label": "経験年数", "type": "select", "options": ["0-1年", "1-2年", "3-4年", "5年以上"]},
                        {"key": "can_teach", "label": "教えられるか", "type": "select", "options": ["はい", "いいえ"]},
                        {"key": "tags", "label": "タグ", "type": "multiselect", "options": ["競技プログラミング", "組み込み開発", "高パフォーマンス"]}
                    ]
                },
                {
                    "name": "Processing",
                    "fields": [
                        {"key": "level", "label": "レベル", "type": "select", "options": ["入門", "初級", "中級", "上級", "エキスパート"]},
                        {"key": "experience_years", "label": "経験年数", "type": "select", "options": ["0-1年", "1-2年", "3-4年", "5年以上"]},
                        {"key": "can_teach", "label": "教えられるか", "type": "select", "options": ["はい", "いいえ"]},
                        {"key": "tags", "label": "タグ", "type": "multiselect", "options": ["クリエイティブコーディング", "ビジュアルアート", "プロトタイピング"]}
                    ]
                }
            ]
        },
        "frameworks": {
            "label": "フレームワーク / ライブラリ",
            "items": [
                {
                    "name": "React",
                    "fields": [
                        {"key": "level", "label": "レベル", "type": "select", "options": ["入門", "初級", "中級", "上級"]},
                        {"key": "usage_period", "label": "使用期間", "type": "select", "options": ["0-6ヶ月", "6-12ヶ月", "1-2年", "3年以上"]},
                        {"key": "primary_use", "label": "主な用途", "type": "multiselect", "options": ["フロントエンド開発", "SPA", "UI設計"]}
                    ]
                },
                {
                    "name": "Django",
                    "fields": [
                        {"key": "level", "label": "レベル", "type": "select", "options": ["入門", "初級", "中級", "上級"]},
                        {"key": "usage_period", "label": "使用期間", "type": "select", "options": ["0-6ヶ月", "6-12ヶ月", "1-2年", "3年以上"]},
                        {"key": "primary_use", "label": "主な用途", "type": "multiselect", "options": ["Webアプリ", "API開発", "管理画面"]}
                    ]
                },
                {
                    "name": "FastAPI",
                    "fields": [
                        {"key": "level", "label": "レベル", "type": "select", "options": ["入門", "初級", "中級", "上級"]},
                        {"key": "usage_period", "label": "使用期間", "type": "select", "options": ["0-6ヶ月", "6-12ヶ月", "1-2年", "3年以上"]},
                        {"key": "primary_use", "label": "主な用途", "type": "multiselect", "options": ["API開発", "マイクロサービス", "バックエンド"]}
                    ]
                }
            ]
        },
        "tools": {
            "label": "ツール / その他",
            "items": [
                {
                    "name": "Git",
                    "fields": [
                        {"key": "usage_style", "label": "使用スタイル", "type": "multiselect", "options": ["GitHub Flow", "GitLab Flow", "Git-Flow"]},
                        {"key": "team_size", "label": "チーム規模", "type": "select", "options": ["1-3人", "4-6人", "7-10人", "11人以上"]}
                    ]
                },
                {
                    "name": "Docker",
                    "fields": [
                        {"key": "usage_context", "label": "利用場面", "type": "multiselect", "options": ["開発環境", "本番環境", "CI/CD"]},
                        {"key": "compose_experience", "label": "Docker Compose経験", "type": "select", "options": ["未経験", "少しある", "十分にある"]}
                    ]
                },
                {
                    "name": "Figma",
                    "fields": [
                        {"key": "usage_context", "label": "利用場面", "type": "multiselect", "options": ["プロトタイピング", "UIデザイン", "共有・レビュー"]},
                        {"key": "team_usage", "label": "チーム利用", "type": "select", "options": ["個人利用", "小規模チーム", "大規模チーム"]}
                    ]
                }
            ]
        },
        "cloud_infrastructure": {
            "label": "クラウド・インフラ",
            "items": [
                {
                    "name": "AWS",
                    "fields": [
                        {"key": "services", "label": "利用サービス", "type": "multiselect", "options": ["EC2", "Lambda", "S3", "RDS", "CloudFormation"]},
                        {"key": "operation_experience", "label": "運用経験", "type": "select", "options": ["未経験", "個人利用", "チーム運用"]}
                    ]
                },
                {
                    "name": "GCP",
                    "fields": [
                        {"key": "services", "label": "利用サービス", "type": "multiselect", "options": ["Compute Engine", "Cloud Functions", "BigQuery", "Cloud Run"]},
                        {"key": "operation_experience", "label": "運用経験", "type": "select", "options": ["未経験", "個人利用", "チーム運用"]}
                    ]
                },
                {
                    "name": "Azure",
                    "fields": [
                        {"key": "services", "label": "利用サービス", "type": "multiselect", "options": ["App Service", "Functions", "Azure SQL", "AKS"]},
                        {"key": "operation_experience", "label": "運用経験", "type": "select", "options": ["未経験", "個人利用", "チーム運用"]}
                    ]
                }
            ]
        },
        "soft_skills": {
            "label": "ソフトスキル",
            "items": [
                {
                    "name": "コミュニケーション",
                    "fields": [
                        {"key": "self_assessment", "label": "自己評価", "type": "select", "options": ["1", "2", "3", "4", "5"]},
                        {"key": "contexts", "label": "活かした場面", "type": "multiselect", "options": ["チーム開発", "顧客折衝", "発表"]}
                    ]
                },
                {
                    "name": "リーダーシップ",
                    "fields": [
                        {"key": "self_assessment", "label": "自己評価", "type": "select", "options": ["1", "2", "3", "4", "5"]},
                        {"key": "contexts", "label": "活かした場面", "type": "multiselect", "options": ["プロジェクト管理", "ハッカソン", "部活動"]}
                    ]
                },
                {
                    "name": "問題解決",
                    "fields": [
                        {"key": "self_assessment", "label": "自己評価", "type": "select", "options": ["1", "2", "3", "4", "5"]},
                        {"key": "contexts", "label": "活かした場面", "type": "multiselect", "options": ["バグ対応", "改善提案", "顧客課題分析"]}
                    ]
                }
            ]
        },
        "language_proficiency": {
            "label": "言語能力",
            "items": [
                {
                    "name": "英語",
                    "fields": [
                        {"key": "level", "label": "レベル", "type": "select", "options": ["基礎", "日常会話", "ビジネス", "ネイティブ"]},
                        {"key": "certifications", "label": "資格", "type": "multiselect", "options": ["TOEIC", "TOEFL", "IELTS", "英検"]},
                        {"key": "usage_context", "label": "活用場面", "type": "multiselect", "options": ["留学", "海外顧客対応", "英語資料作成"]}
                    ]
                },
                {
                    "name": "日本語",
                    "fields": [
                        {"key": "level", "label": "レベル", "type": "select", "options": ["基礎", "日常会話", "ビジネス", "ネイティブ"]},
                        {"key": "certifications", "label": "資格", "type": "multiselect", "options": ["JLPT N1", "JLPT N2", "ビジネス日本語検定"]},
                        {"key": "usage_context", "label": "活用場面", "type": "multiselect", "options": ["顧客対応", "社内文書作成", "プレゼンテーション"]}
                    ]
                }
            ]
        }
    },
    "experiences": [
        {
            "name": "長期インターン・アルバイト",
            "categories": [
                {
                    "name": "IT企業",
                    "fields": [
                        {"key": "summary", "label": "概要", "type": "textarea"},
                        {"key": "period", "label": "期間", "type": "select", "options": ["1-3ヶ月", "4-6ヶ月", "7-12ヶ月", "1年以上"]},
                        {"key": "tags", "label": "タグ", "type": "multiselect", "options": ["プログラミング", "Python", "プロジェクト管理", "AI"]}
                    ]
                },
                {
                    "name": "飲食店",
                    "fields": [
                        {"key": "summary", "label": "概要", "type": "textarea"},
                        {"key": "period", "label": "期間", "type": "select", "options": ["1-3ヶ月", "4-6ヶ月", "7-12ヶ月", "1年以上"]},
                        {"key": "tags", "label": "タグ", "type": "multiselect", "options": ["接客", "チームワーク", "リーダー経験"]}
                    ]
                }
            ]
        },
        {
            "name": "ハッカソン",
            "fields": [
                {"key": "title", "label": "タイトル", "type": "text"},
                {"key": "summary", "label": "概要", "type": "textarea"},
                {"key": "tags", "label": "タグ", "type": "multiselect", "options": ["プロトタイピング", "UI/UX", "受賞"]}
            ]
        },
        {
            "name": "講義・実験",
            "fields": [
                {"key": "course_name", "label": "講義名", "type": "text"},
                {"key": "summary", "label": "概要", "type": "textarea"},
                {"key": "tags", "label": "タグ", "type": "multiselect", "options": ["プログラミング", "ロボティクス", "AI"]}
            ]
        },
        {
            "name": "留学",
            "fields": [
                {"key": "country_city", "label": "国・都市", "type": "text"},
                {"key": "period", "label": "期間", "type": "select", "options": ["1-3ヶ月", "4-6ヶ月", "7-12ヶ月", "1年以上"]},
                {"key": "tags", "label": "タグ", "type": "multiselect", "options": ["語学", "文化交流", "研究"]}
            ]
        },
        {
            "name": "その他プロジェクト",
            "fields": [
                {"key": "title", "label": "タイトル", "type": "text"},
                {"key": "summary", "label": "概要", "type": "textarea"},
                {"key": "tags", "label": "タグ", "type": "multiselect", "options": ["個人開発", "チーム開発", "ボランティア"]}
            ]
        }
    ],
    "additional_sections": [
        {"key": "awards", "label": "受賞歴"},
        {"key": "hobbies", "label": "趣味"},
        {"key": "career_interest", "label": "キャリアの志向性"},
        {"key": "education_history", "label": "学歴・職歴"}
    ]
}


def get_selection_data() -> Dict[str, Any]:
    """Return a deepcopy to avoid accidental mutation of the source dataset."""
    return deepcopy(SELECTION_DATA)
