"""
Canonical dropdown option metadata for the SkillMap application.

The frontend can request this module over the API to populate select inputs
without hardcoding labels or hierarchies. Text is stored with explicit unicode
escapes so the file remains ASCII while still providing Japanese labels.
"""

SKILLMAP_OPTIONS = {
    "skills": {
        "sections": [
            {
                "value": "programming_languages",
                "label": "\u30d7\u30ed\u30b0\u30e9\u30df\u30f3\u30b0\u8a00\u8a9e",
                "items": [
                    {
                        "value": "python",
                        "label": "Python",
                        "suggested_tags": [
                            {"value": "machine_learning", "label": "\u6a5f\u68b0\u5b66\u7fd2"},
                            {"value": "backend", "label": "\u30d0\u30c3\u30af\u30a8\u30f3\u30c9"},
                            {"value": "data_analysis", "label": "\u30c7\u30fc\u30bf\u5206\u6790"},
                        ],
                    },
                    {
                        "value": "javascript",
                        "label": "JavaScript",
                        "suggested_tags": [
                            {"value": "frontend", "label": "\u30d5\u30ed\u30f3\u30c8\u30a8\u30f3\u30c9"},
                            {"value": "react", "label": "React"},
                            {"value": "web_app", "label": "\u30a6\u30a7\u30d6\u30a2\u30d7\u30ea"},
                        ],
                    },
                    {
                        "value": "cpp",
                        "label": "C++",
                        "suggested_tags": [
                            {"value": "embedded", "label": "\u57fa\u677f\u5236\u5fa1"},
                            {"value": "high_performance", "label": "\u9ad8\u901f\u5316"},
                            {"value": "competitive_programming", "label": "\u7af6\u6280\u30d7\u30ed\u30b0\u30e9\u30df\u30f3\u30b0"},
                        ],
                    },
                ],
            },
            {
                "value": "frameworks",
                "label": "\u30d5\u30ec\u30fc\u30e0\u30ef\u30fc\u30af",
                "items": [
                    {"value": "react", "label": "React"},
                    {"value": "vue", "label": "Vue.js"},
                    {"value": "django", "label": "Django"},
                    {"value": "flask", "label": "Flask"},
                ],
            },
            {
                "value": "tools",
                "label": "\u30c4\u30fc\u30eb\u30fb\u305d\u306e\u4ed6",
                "items": [
                    {"value": "git", "label": "Git"},
                    {"value": "docker", "label": "Docker"},
                    {"value": "figma", "label": "Figma"},
                    {"value": "notion", "label": "Notion"},
                ],
            },
            {
                "value": "cloud",
                "label": "\u30af\u30e9\u30a6\u30c9\u30fb\u30a4\u30f3\u30d5\u30e9",
                "items": [
                    {"value": "aws", "label": "AWS"},
                    {"value": "azure", "label": "Azure"},
                    {"value": "gcp", "label": "GCP"},
                    {"value": "heroku", "label": "Heroku"},
                ],
            },
            {
                "value": "soft_skills",
                "label": "\u30bd\u30d5\u30c8\u30b9\u30ad\u30eb",
                "items": [
                    {"value": "communication", "label": "\u30b3\u30df\u30e5\u30cb\u30b1\u30fc\u30b7\u30e7\u30f3"},
                    {"value": "leadership", "label": "\u30ea\u30fc\u30c0\u30fc\u30b7\u30c3\u30d7"},
                    {"value": "problem_solving", "label": "\u554f\u984c\u89e3\u6c7a"},
                    {"value": "teamwork", "label": "\u30c1\u30fc\u30e0\u30ef\u30fc\u30af"},
                ],
            },
            {
                "value": "languages",
                "label": "\u8a00\u8a9e\u80fd\u529b",
                "items": [
                    {
                        "value": "english",
                        "label": "\u82f1\u8a9e",
                        "levels": [
                            {"value": "beginner", "label": "Beginner"},
                            {"value": "intermediate", "label": "Intermediate"},
                            {"value": "advanced", "label": "Advanced"},
                            {"value": "native", "label": "Native"},
                        ],
                    },
                    {
                        "value": "japanese",
                        "label": "\u65e5\u672c\u8a9e",
                        "levels": [
                            {"value": "n3", "label": "JLPT N3"},
                            {"value": "n2", "label": "JLPT N2"},
                            {"value": "n1", "label": "JLPT N1"},
                            {"value": "native", "label": "Native"},
                        ],
                    },
                ],
            },
        ],
        "fields": {
            "level": {
                "label": "\u30ec\u30d9\u30eb",
                "options": [
                    {"value": 1, "label": "1 - \u521d\u7d1a"},
                    {"value": 2, "label": "2 - \u521d\u4e2d\u7d1a"},
                    {"value": 3, "label": "3 - \u4e2d\u7d1a"},
                    {"value": 4, "label": "4 - \u4e0a\u7d1a"},
                    {"value": 5, "label": "5 - \u30a8\u30ad\u30b9\u30d1\u30fc\u30c8"},
                ],
            },
            "experience_years": {
                "label": "\u7d4c\u9a13\u5e74\u6570",
                "options": [
                    {"value": "lt_1", "label": "\u301c1\u5e74"},
                    {"value": "1_2", "label": "1\u20132\u5e74"},
                    {"value": "3_5", "label": "3\u20135\u5e74"},
                    {"value": "gt_5", "label": "5\u5e74\u4ee5\u4e0a"},
                ],
            },
            "can_teach": {
                "label": "\u6559\u3048\u3089\u308c\u308b\u304b",
                "options": [
                    {"value": True, "label": "\u306f\u3044"},
                    {"value": False, "label": "\u3044\u3044\u3048"},
                ],
            },
            "tags": {
                "label": "Tags",
                "options": [
                    {"value": "machine_learning", "label": "\u6a5f\u68b0\u5b66\u7fd2"},
                    {"value": "backend", "label": "\u30d0\u30c3\u30af\u30a8\u30f3\u30c9"},
                    {"value": "frontend", "label": "\u30d5\u30ed\u30f3\u30c8\u30a8\u30f3\u30c9"},
                    {"value": "data_science", "label": "\u30c7\u30fc\u30bf\u30b5\u30a4\u30a8\u30f3\u30b9"},
                    {"value": "automation", "label": "\u81ea\u52d5\u5316"},
                    {"value": "devops", "label": "DevOps"},
                ],
            },
        },
    },
    "experiences": {
        "sections": [
            {
                "value": "long_term_part_time",
                "label": "\u9577\u671f\u30a4\u30f3\u30bf\u30fc\u30f3\u30fb\u30a2\u30eb\u30d0\u30a4\u30c8",
                "children": [
                    {
                        "value": "it_company",
                        "label": "IT\u4f01\u696d",
                        "fields": ["summary", "period", "tags"],
                        "suggested_tags": [
                            {"value": "programming", "label": "\u30d7\u30ed\u30b0\u30e9\u30df\u30f3\u30b0"},
                            {"value": "python", "label": "Python"},
                            {"value": "team_development", "label": "\u30c1\u30fc\u30e0\u958b\u767a"},
                        ],
                    },
                    {
                        "value": "food_service",
                        "label": "\u98df\u54c1\u5e97",
                        "fields": ["summary", "period", "tags"],
                        "suggested_tags": [
                            {"value": "customer_service", "label": "\u63a5\u5ba2"},
                            {"value": "management", "label": "\u5e97\u8217\u904b\u55b6"},
                            {"value": "teamwork", "label": "\u30c1\u30fc\u30e0\u30ef\u30fc\u30af"},
                        ],
                    },
                ],
            },
            {
                "value": "hackathon",
                "label": "\u30cf\u30c3\u30ab\u30bd\u30f3",
                "children": [
                    {
                        "value": "project",
                        "label": "\u30d7\u30ed\u30b8\u30a7\u30af\u30c8",
                        "fields": ["title", "summary", "tags"],
                        "suggested_tags": [
                            {"value": "prototype", "label": "\u30d7\u30ed\u30c8\u30bf\u30a4\u30d7"},
                            {"value": "presentation", "label": "\u767a\u8868"},
                            {"value": "award", "label": "\u53d7\u8cde"},
                        ],
                    }
                ],
            },
            {
                "value": "academic",
                "label": "\u8b1b\u7fa9\u30fb\u5b9f\u9a13",
                "children": [
                    {
                        "value": "study_abroad",
                        "label": "\u7559\u5b66",
                        "fields": ["country_city", "period", "tags"],
                        "suggested_tags": [
                            {"value": "global", "label": "\u30b0\u30ed\u30fc\u30d0\u30eb"},
                            {"value": "research", "label": "\u7814\u7a76"},
                            {"value": "language_learning", "label": "\u8a00\u8a9e\u5b66\u7fd2"},
                        ],
                        "choices": {
                            "country_city": [
                                {"value": "us_sf", "label": "USA / San Francisco"},
                                {"value": "uk_london", "label": "UK / London"},
                                {"value": "jp_tokyo", "label": "\u65e5\u672c / \u6771\u4eac"},
                            ]
                        },
                    }
                ],
            },
            {
                "value": "other_projects",
                "label": "\u305d\u306e\u4ed6\u30d7\u30ed\u30b8\u30a7\u30af\u30c8",
                "children": [
                    {
                        "value": "personal_dev",
                        "label": "\u500b\u4eba\u958b\u767a",
                        "fields": ["title", "summary", "tags"],
                    },
                    {
                        "value": "volunteer",
                        "label": "\u30dc\u30e9\u30f3\u30c6\u30a3\u30a2",
                        "fields": ["title", "summary", "tags"],
                    },
                ],
            },
        ],
        "fields": {
            "period": {
                "label": "\u671f\u9593",
                "options": [
                    {"value": "lt_3m", "label": "\u301c3\u30f6\u6708"},
                    {"value": "half_year", "label": "6\u30f6\u6708\u524d\u5f8c"},
                    {"value": "one_year", "label": "1\u5e74\u524d\u5f8c"},
                    {"value": "multi_year", "label": "2\u5e74\u4ee5\u4e0a"},
                ],
            },
            "tags": {
                "label": "Tags",
                "options": [
                    {"value": "programming", "label": "\u30d7\u30ed\u30b0\u30e9\u30df\u30f3\u30b0"},
                    {"value": "design", "label": "\u30c7\u30b6\u30a4\u30f3"},
                    {"value": "business", "label": "\u30d3\u30b8\u30cd\u30b9"},
                    {"value": "team_lead", "label": "\u30c1\u30fc\u30e0\u30ea\u30fc\u30c9"},
                    {"value": "international", "label": "\u56fd\u969b\u30b3\u30df\u30e5\u30cb\u30b1\u30fc\u30b7\u30e7\u30f3"},
                ],
            },
        },
    },
    "additional": {
        "label": "\u305d\u306e\u4ed6\u306e\u9805\u76ee\u6848",
        "items": [
            {"value": "awards", "label": "\u53d7\u8cde\u6b74"},
            {"value": "hobbies", "label": "\u8da3\u5473"},
            {"value": "career_orientation", "label": "\u30ad\u30e3\u30ea\u30a2\u306e\u5fd7\u5411\u6027"},
            {"value": "education_work_history", "label": "\u5b66\u6b74\u30fb\u8077\u6b74"},
        ],
    },
}


