/**
 * スキルマスターデータ
 * 
 * スキル入力フォームで使用されるスキル選択肢を管理します。
 */

export interface SkillCategory {
  id: string;
  name: string;
  skills: string[];
}

/**
 * カテゴリごとのスキル選択肢
 */
export const SKILL_OPTIONS: Record<string, string[]> = {
  'プログラミング言語': [
    'JavaScript', 'TypeScript', 'Python', 'Java', 'C#', 'C++', 'C', 'Go', 'Rust',
    'PHP', 'Ruby', 'Swift', 'Kotlin', 'Dart', 'Scala', 'R', 'MATLAB', 'その他'
  ],
  'フレームワーク・ライブラリ': [
    'React', 'Vue.js', 'Angular', 'Next.js', 'Nuxt.js', 'Express.js', 'Nest.js',
    'Django', 'Flask', 'FastAPI', 'Spring Boot', 'Laravel', 'Ruby on Rails',
    'ASP.NET', 'jQuery', 'TensorFlow', 'PyTorch','OpenCV', 'その他'
  ],
  'ツール・その他': [
    'Git', 'GitHub', 'GitLab', 'Docker', 'Kubernetes', 'Jenkins', 'CircleCI',
    'GitHub Actions', 'Webpack', 'Vite', 'Babel', 'ESLint', 'Prettier',
    'Jira', 'Confluence', 'Figma', 'Photoshop', 'Illustrator', 'Excel', 'PowerPoint', 'その他'
  ],
  'クラウド・インフラ': [
    'AWS', 'Azure', 'Google Cloud', 'Firebase', 'Heroku', 'Vercel', 'Netlify',
    'Linux', 'Ubuntu', 'CentOS', 'Nginx', 'Apache', 'MySQL', 'PostgreSQL',
    'MongoDB', 'Redis', 'IoT', 'その他'
  ],
  'ソフトスキル': [
    'チームリーダーシップ', 'プロジェクト管理', 'コミュニケーション', 'プレゼンテーション',
    'メンタリング', '問題解決能力', '批判的思考', 'アジャイル開発', 'スクラム',
    'ドキュメント作成', '資料作成', 'クライアントワーク', 'その他'
  ],
  '言語能力': [
    '日本語', '英語', '中国語', '韓国語', 'スペイン語', 'フランス語', 'ドイツ語',
    'イタリア語', 'ポルトガル語', 'ロシア語', 'アラビア語', 'その他'
  ]
};

/**
 * スキルカテゴリの配列
 */
export const SKILL_CATEGORIES = Object.keys(SKILL_OPTIONS);

/**
 * 全スキル名のフラットな配列（重複なし）
 */
export const ALL_SKILL_NAMES: string[] = Array.from(
  new Set(
    Object.values(SKILL_OPTIONS).flat()
  )
).filter(skill => skill !== 'その他').sort();

/**
 * カテゴリ情報を含むスキルカテゴリの配列
 */
export const SKILL_CATEGORY_LIST: SkillCategory[] = Object.entries(SKILL_OPTIONS).map(([name, skills]) => ({
  id: name,
  name: name,
  skills: skills,
}));

/**
 * 特定のカテゴリのスキル選択肢を取得
 */
export function getSkillOptionsForCategory(category: string): string[] {
  return SKILL_OPTIONS[category] || [];
}

/**
 * スキル名でカテゴリを検索
 */
export function getCategoryForSkill(skillName: string): string | null {
  for (const [category, skills] of Object.entries(SKILL_OPTIONS)) {
    if (skills.includes(skillName)) {
      return category;
    }
  }
  return null;
}

