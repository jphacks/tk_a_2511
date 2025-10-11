/**
 * タグマスターデータ
 * 
 * スキルや経験に付与できるタグの一覧を管理します。
 * カテゴリ別に分類されており、サジェスト機能で使用されます。
 */

export interface TagCategory {
  id: string;
  name: string;
  tags: string[];
  color?: string;
}

/**
 * 技術関連のタグ
 */
export const TECHNOLOGY_TAGS = [
  // 開発領域
  'フロントエンド',
  'バックエンド',
  'フルスタック',
  'モバイル開発',
  'Web開発',
  'デスクトップ開発',
  'ゲーム開発',
  
  // 技術分野
  '機械学習',
  'データ分析',
  'データサイエンス',
  'AI',
  '深層学習',
  '自然言語処理',
  'コンピュータビジョン',
  
  // アーキテクチャ
  'マイクロサービス',
  'REST API',
  'GraphQL',
  'WebSocket',
  'サーバーレス',
  
  // インフラ・DevOps
  'クラウド',
  'インフラ',
  'DevOps',
  'CI/CD',
  'コンテナ',
  'オーケストレーション',
  
  // データベース
  'SQL',
  'NoSQL',
  'データベース設計',
  
  // セキュリティ
  'セキュリティ',
  '認証・認可',
  '暗号化',

  // ハードウェア系スキル
  '回路設計',
  'デジタル回路',
  'アナログ回路',
  'デジタル信号処理',
  'アナログ信号処理',
  'デジタル回路設計',
  'アナログ回路設計',
];

/**
 * スキル・能力関連のタグ
 */
export const SKILL_TAGS = [
  // ソフトスキル
  'チームワーク',
  'リーダーシップ',
  'コミュニケーション',
  'プレゼンテーション',
  'メンタリング',
  '教育',
  '問題解決',
  '批判的思考',
  '創造性',
  '適応力',
  
  // プロジェクト管理
  'プロジェクト管理',
  'アジャイル開発',
  'スクラム',
  'カンバン',
  'タスク管理',
  
  // ドキュメンテーション
  'ドキュメント作成',
  '技術文書',
  'API設計',
  '資料作成',
  'クライアントワーク',
  
  // レビュー・品質管理
  'コードレビュー',
  'テスト',
  '品質保証',
  'デバッグ',
];

/**
 * 資格・語学関連のタグ
 */
export const CERTIFICATION_TAGS = [
  // IT資格
  '基本情報技術者',
  '応用情報技術者',
  'データベーススペシャリスト',
  'ネットワークスペシャリスト',
  '情報処理安全確保支援士',
  
  // クラウド資格
  'AWS認定',
  'AWS SAA',
  'AWS DVA',
  'AWS SOA',
  'Azure認定',
  'GCP認定',
  
  // ベンダー資格
  'Google認定',
  'Microsoft認定',
  'Oracle認定',
  'Cisco認定',
  
  // 語学資格
  'TOEIC',
  'TOEFL',
  'IELTS',
  '英検',
  'HSK',
  'JLPT',
  
  // その他
  'PMP',
  'Scrum Master',
];

/**
 * 業務・プロジェクト関連のタグ
 */
export const PROJECT_TAGS = [
  // 開発フェーズ
  '要件定義',
  '設計',
  '実装',
  'テスト',
  'デプロイ',
  '運用',
  '保守',
  
  // 役割
  'チームリーダー',
  'テックリード',
  'メンター',
  'コントリビューター',
  
  // 成果
  '新規開発',
  '機能追加',
  'リファクタリング',
  'パフォーマンス改善',
  'バグ修正',
  '技術選定',
  '社会実装',
  
  // 規模
  '個人開発',
  'チーム開発',
  '大規模開発',
  
  // その他
  'OSS',
  'オープンソース',
  'コントリビューション',
  'ハッカソン',
  '受賞',
  '優勝経験'
];

/**
 * ビジネス・その他のタグ
 */
export const BUSINESS_TAGS = [
  // 業界
  'Web業界',
  'IT業界',
  '金融',
  '医療',
  '教育',
  'EC',
  'ゲーム',
  'エンターテイメント',
  
  // ビジネススキル
  '顧客対応',
  '営業',
  'マーケティング',
  '企画',
  'プレゼン',
  '提案',
  
  // その他
  '接客',
  'カスタマーサポート',
  '異文化理解',
  'グローバル',
  '英語',
  'ビジネスレベル',
  'ネイティブ',
];

/**
 * 全てのタグカテゴリ
 */
export const TAG_CATEGORIES: TagCategory[] = [
  {
    id: 'technology',
    name: '技術',
    tags: TECHNOLOGY_TAGS,
    color: '#3B82F6',
  },
  {
    id: 'skill',
    name: 'スキル・能力',
    tags: SKILL_TAGS,
    color: '#10B981',
  },
  {
    id: 'certification',
    name: '資格・語学',
    tags: CERTIFICATION_TAGS,
    color: '#F59E0B',
  },
  {
    id: 'project',
    name: 'プロジェクト',
    tags: PROJECT_TAGS,
    color: '#8B5CF6',
  },
  {
    id: 'business',
    name: 'ビジネス・その他',
    tags: BUSINESS_TAGS,
    color: '#EC4899',
  },
];

/**
 * 全タグの配列（重複なし）
 */
export const ALL_TAGS: string[] = Array.from(
  new Set([
    ...TECHNOLOGY_TAGS,
    ...SKILL_TAGS,
    ...CERTIFICATION_TAGS,
    ...PROJECT_TAGS,
    ...BUSINESS_TAGS,
  ])
).sort();

/**
 * スキルカテゴリに応じた推奨タグを取得
 */
export function getRecommendedTagsForSkillCategory(category: string): string[] {
  const categoryMap: { [key: string]: string[] } = {
    'プログラミング言語': [...TECHNOLOGY_TAGS, ...PROJECT_TAGS],
    'フレームワーク・ライブラリ': [...TECHNOLOGY_TAGS, ...PROJECT_TAGS],
    'ツール・その他': [...TECHNOLOGY_TAGS, ...PROJECT_TAGS, ...SKILL_TAGS],
    'クラウド・インフラ': [...TECHNOLOGY_TAGS, ...CERTIFICATION_TAGS],
    'ソフトスキル': [...SKILL_TAGS, ...BUSINESS_TAGS],
    '言語能力': [...CERTIFICATION_TAGS, ...BUSINESS_TAGS],
  };
  
  return Array.from(new Set(categoryMap[category] || ALL_TAGS));
}

/**
 * 経験タイプに応じた推奨タグを取得
 * 
 * 注意: この関数はタグのみを返します。
 * スキル名も含めたい場合は、getRecommendedTagsForExperience()を使用してください。
 */
export function getRecommendedTagsForExperienceType(experienceType: string): string[] {
  const typeMap: { [key: string]: string[] } = {
    '長期インターン': [...TECHNOLOGY_TAGS, ...SKILL_TAGS, ...PROJECT_TAGS],
    'ハッカソン': [...PROJECT_TAGS, ...SKILL_TAGS, ...TECHNOLOGY_TAGS],
    '講義': [...TECHNOLOGY_TAGS, ...SKILL_TAGS],
    '留学': [...BUSINESS_TAGS, ...CERTIFICATION_TAGS, ...SKILL_TAGS],
    '資格取得': [...CERTIFICATION_TAGS],
    '研究活動': [...TECHNOLOGY_TAGS, ...SKILL_TAGS, ...PROJECT_TAGS],
  };
  
  return Array.from(new Set(typeMap[experienceType] || ALL_TAGS));
}

/**
 * 経験タイプに応じた推奨タグを取得（スキル名を含む）
 * 
 * この関数は、タグに加えてスキル名（Python, Reactなど）も候補に含めます。
 * スキルデータは動的にインポートする必要があるため、
 * 呼び出し側でskillNamesを渡してください。
 */
export function getRecommendedTagsForExperience(
  experienceType: string,
  skillNames: string[] = []
): string[] {
  const baseTags = getRecommendedTagsForExperienceType(experienceType);
  return Array.from(new Set([...skillNames, ...baseTags])).sort();
}

/**
 * タグを検索（部分一致）
 */
export function searchTags(query: string, suggestions: string[] = ALL_TAGS): string[] {
  if (!query.trim()) {
    return suggestions;
  }
  
  const lowerQuery = query.toLowerCase();
  return suggestions.filter(tag => 
    tag.toLowerCase().includes(lowerQuery)
  );
}

