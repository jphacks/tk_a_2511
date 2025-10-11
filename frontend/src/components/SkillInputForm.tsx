import React, { useState } from 'react';
import { Skill } from '../types';

interface SkillInputFormProps {
  initialData?: Skill[];
  onNext: (data: Skill[]) => void;
  onBack: () => void;
}

// カテゴリごとのスキル選択肢
const SKILL_OPTIONS: Record<string, string[]> = {
  'プログラミング言語': [
    'JavaScript', 'TypeScript', 'Python', 'Java', 'C#', 'C++', 'C', 'Go', 'Rust',
    'PHP', 'Ruby', 'Swift', 'Kotlin', 'Dart', 'Scala', 'R', 'MATLAB', 'その他'
  ],
  'フレームワーク・ライブラリ': [
    'React', 'Vue.js', 'Angular', 'Next.js', 'Nuxt.js', 'Express.js', 'Nest.js',
    'Django', 'Flask', 'FastAPI', 'Spring Boot', 'Laravel', 'Ruby on Rails',
    'ASP.NET', 'jQuery', 'TensorFlow', 'PyTorch', 'その他'
  ],
  'ツール・その他': [
    'Git', 'GitHub', 'GitLab', 'Docker', 'Kubernetes', 'Jenkins', 'CircleCI',
    'GitHub Actions', 'Webpack', 'Vite', 'Babel', 'ESLint', 'Prettier',
    'Jira', 'Confluence', 'Figma', 'Photoshop', 'Illustrator', 'その他'
  ],
  'クラウド・インフラ': [
    'AWS', 'Azure', 'Google Cloud', 'Firebase', 'Heroku', 'Vercel', 'Netlify',
    'Linux', 'Ubuntu', 'CentOS', 'Nginx', 'Apache', 'MySQL', 'PostgreSQL',
    'MongoDB', 'Redis', 'その他'
  ],
  'ソフトスキル': [
    'チームリーダーシップ', 'プロジェクト管理', 'コミュニケーション', 'プレゼンテーション',
    'メンタリング', '問題解決能力', '批判的思考', 'アジャイル開発', 'スクラム',
    'ドキュメント作成', 'その他'
  ],
  '言語能力': [
    '日本語', '英語', '中国語', '韓国語', 'スペイン語', 'フランス語', 'ドイツ語',
    'イタリア語', 'ポルトガル語', 'ロシア語', 'アラビア語', 'その他'
  ]
};

const CATEGORIES = Object.keys(SKILL_OPTIONS);

interface CategorySkills {
  [category: string]: Skill[];
}

const SkillInputForm: React.FC<SkillInputFormProps> = ({ initialData, onNext, onBack }) => {
  // カテゴリごとにスキルを管理
  const [categorySkills, setCategorySkills] = useState<CategorySkills>(() => {
    const initial: CategorySkills = {};
    CATEGORIES.forEach(cat => {
      initial[cat] = [];
    });
    
    // 既存データがあればカテゴリごとに振り分け
    if (initialData && initialData.length > 0) {
      initialData.forEach(skill => {
        if (initial[skill.category]) {
          initial[skill.category].push(skill);
        }
      });
    }
    
    return initial;
  });

  const [expandedCategories, setExpandedCategories] = useState<Set<string>>(new Set(CATEGORIES));
  const [isCapturing, setIsCapturing] = useState(false);

  const captureAndAutoFill = async () => {
    try {
      setIsCapturing(true);
      // 画面キャプチャ（ユーザー選択）
      // @ts-ignore - 型差異回避
      const mediaStream: MediaStream = await navigator.mediaDevices.getDisplayMedia({ video: true, audio: false });

      const video = document.createElement('video');
      video.srcObject = mediaStream;
      await video.play();
      // 少し待って映像サイズが取得できるようにする
      await new Promise(r => setTimeout(r, 200));

      const canvas = document.createElement('canvas');
      canvas.width = video.videoWidth;
      canvas.height = video.videoHeight;
      const ctx = canvas.getContext('2d');
      if (!ctx) throw new Error('CanvasContext取得に失敗');
      ctx.drawImage(video, 0, 0, canvas.width, canvas.height);

      const blob: Blob = await new Promise((resolve, reject) => {
        canvas.toBlob(b => {
          if (!b) return reject(new Error('toBlobに失敗'));
          resolve(b);
        }, 'image/png');
      });

      // ストリーム停止
      mediaStream.getVideoTracks().forEach(t => t.stop());

      // OCR API 呼び出し
      const formData = new FormData();
      formData.append('file', new File([blob], 'capture.png', { type: 'image/png' }));
      const ocrRes = await fetch('http://localhost:5100/api/ocr-code-from-image', {
        method: 'POST',
        body: formData
      });
      if (!ocrRes.ok) throw new Error('OCR API 呼び出しに失敗しました');
      const { code_text } = await ocrRes.json();
      if (!code_text || !String(code_text).trim()) throw new Error('OCRでコードが抽出できませんでした');

      // 予測 API 呼び出し
      const predictRes = await fetch('http://localhost:5100/api/predict-proficiency', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ code_text })
      });
      if (!predictRes.ok) throw new Error('習熟度予測 API 呼び出しに失敗しました');
      const { language, proficiency } = await predictRes.json();
      if (!language) throw new Error('言語判定に失敗しました');

      // プログラミング言語カテゴリに追加
      const newSkill: Skill = { 
        name: language, 
        category: 'プログラミング言語', 
        level: Number(proficiency) || 3,
        years: 1,
        tags: []
      };
      setCategorySkills(prev => ({
        ...prev,
        'プログラミング言語': [...prev['プログラミング言語'], newSkill]
      }));
      alert(`自動入力: ${language} / レベル: ${newSkill.level}`);
    } catch (err) {
      console.error(err);
      alert('キャプチャまたは解析でエラーが発生しました');
    } finally {
      setIsCapturing(false);
    }
  };

  const toggleCategory = (category: string) => {
    const newExpanded = new Set(expandedCategories);
    if (newExpanded.has(category)) {
      newExpanded.delete(category);
    } else {
      newExpanded.add(category);
    }
    setExpandedCategories(newExpanded);
  };

  const showCaptureInfo = () => {
    alert(
      '📸 キャプチャ機能について\n\n' +
      'コードエディタの画面をキャプチャすると、AIが自動的にプログラミング言語と習熟度を判定します。\n\n' +
      '使い方：\n' +
      '1. 📸 キャプチャボタンをクリック\n' +
      '2. コードが表示されている画面を選択\n' +
      '3. 自動的に言語と習熟度が判定され、スキルが追加されます'
    );
  };

  const addSkillToCategory = (category: string) => {
    setCategorySkills(prev => ({
      ...prev,
      [category]: [
        ...prev[category],
        { name: '', category, level: 3, years: 1, tags: [] }
      ]
    }));
  };

  const removeSkillFromCategory = (category: string, index: number) => {
    setCategorySkills(prev => ({
      ...prev,
      [category]: prev[category].filter((_, i) => i !== index)
    }));
  };

  const updateSkillInCategory = (
    category: string,
    index: number,
    field: keyof Skill,
    value: string | number
  ) => {
    setCategorySkills(prev => ({
      ...prev,
      [category]: prev[category].map((skill, i) =>
        i === index ? { ...skill, [field]: value } : skill
      )
    }));
  };

  const handleSubmit = (e: React.FormEvent) => {
    e.preventDefault();
    
    // 全カテゴリのスキルを1つの配列にまとめる
    const allSkills: Skill[] = [];
    Object.entries(categorySkills).forEach(([category, skills]) => {
      skills.forEach(skill => {
        if (skill.name.trim() !== '') {
          allSkills.push(skill);
        }
      });
    });

    if (allSkills.length === 0) {
      alert('少なくとも1つのスキルを入力してください');
      return;
    }

    onNext(allSkills);
  };

  return (
    <div className="max-w-6xl mx-auto p-6 bg-background-light rounded-lg shadow-lg">
      <div className="mb-6">
        <h2 className="text-2xl font-bold text-gray-800">スキル情報入力</h2>
        <p className="text-sm text-gray-600 mt-2">ステップ 2 / 3</p>
        <p className="text-sm text-gray-500 mt-1">各カテゴリからスキルを選択して入力してください</p>
      </div>
      
      <form onSubmit={handleSubmit} className="space-y-4">
        {CATEGORIES.map(category => {
          const skills = categorySkills[category];
          const isExpanded = expandedCategories.has(category);
          
          return (
            <div key={category} className="bg-background-lighter rounded-lg border border-gray-200">
              {/* カテゴリヘッダー */}
              <div
                className="flex justify-between items-center p-4"
              >
                <div className="flex items-center space-x-3">
                  <span className="text-lg font-semibold text-gray-700">{category}</span>
                  {skills.length > 0 && (
                    <span className="px-2 py-1 bg-primary-500 text-white text-xs rounded-full">
                      {skills.length}
                    </span>
                  )}
                </div>
                <div className="flex items-center space-x-2">
                  {/* プログラミング言語の場合のみキャプチャボタンを表示 */}
                  {category === 'プログラミング言語' && (
                    <>
                      <div className="relative">
                        <button
                          type="button"
                          onClick={(e) => {
                            e.stopPropagation();
                            captureAndAutoFill();
                          }}
                          disabled={isCapturing}
                          className="px-3 py-1 bg-accent-500 text-white text-sm rounded-md hover:bg-accent-600 disabled:bg-gray-400 transition-colors flex items-center space-x-1"
                        >
                          <span>📸</span>
                          <span>{isCapturing ? '解析中...' : 'キャプチャ'}</span>
                        </button>
                      </div>
                      <button
                        type="button"
                        onClick={(e) => {
                          e.stopPropagation();
                          showCaptureInfo();
                        }}
                        className="w-6 h-6 bg-gray-200 text-gray-600 rounded-full hover:bg-gray-300 transition-colors flex items-center justify-center"
                        title="キャプチャ機能について"
                      >
                        <svg className="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                          <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M13 16h-1v-4h-1m1-4h.01M21 12a9 9 0 11-18 0 9 9 0 0118 0z" />
                        </svg>
                      </button>
                    </>
                  )}
                  <button
                    type="button"
                    onClick={(e) => {
                      e.stopPropagation();
                      addSkillToCategory(category);
                    }}
                    className="px-3 py-1 bg-secondary-600 text-white text-sm rounded-md hover:bg-secondary-700 transition-colors"
                  >
                    + 追加
                  </button>
                  <button
                    type="button"
                    onClick={(e) => {
                      e.stopPropagation();
                      toggleCategory(category);
                    }}
                    className="w-6 h-6 text-gray-600 rounded-full hover:bg-gray-200 transition-colors flex items-center justify-center"
                  >
                    <svg
                      className={`w-5 h-5 text-gray-500 transition-transform ${
                        isExpanded ? 'transform rotate-180' : ''
                      }`}
                      fill="none"
                      stroke="currentColor"
                      viewBox="0 0 24 24"
                      >
                      <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M19 9l-7 7-7-7" />
                    </svg>
                  </button>
                </div>
              </div>

              {/* カテゴリ内容 */}
              {isExpanded && (
                <div className="p-4 pt-0 space-y-3">
                  {skills.length === 0 ? (
                    <p className="text-sm text-gray-500 text-center py-4">
                      このカテゴリにはまだスキルが追加されていません
                    </p>
                  ) : (
                    skills.map((skill, index) => (
                      <div key={index} className="bg-background-lighter p-4 rounded-md border border-gray-200">
                        <div className="flex justify-between items-center mb-3">
                          <span className="text-sm font-medium text-gray-600">
                            スキル {index + 1}
                          </span>
                          <button
                            type="button"
                            onClick={() => removeSkillFromCategory(category, index)}
                            className="text-gray-500 hover:text-gray-700 text-sm font-medium"
                          >
                            削除
                          </button>
                        </div>
                        
                        <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
                          {/* スキル名 */}
                          <div>
                            <label className="block text-sm font-medium text-gray-700 mb-1">
                              スキル名 *
                            </label>
                            <select
                              required
                              value={skill.name}
                              onChange={(e) => updateSkillInCategory(category, index, 'name', e.target.value)}
                              className="w-full px-3 py-2 border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-primary-500"
                            >
                              <option value="">選択してください</option>
                              {SKILL_OPTIONS[category].map(option => (
                                <option key={option} value={option}>{option}</option>
                              ))}
                            </select>
                          </div>

                          {/* レベル */}
                          <div>
                            <label className="block text-sm font-medium text-gray-700 mb-1">
                              レベル *
                            </label>
                            <select
                              required
                              value={skill.level}
                              onChange={(e) => updateSkillInCategory(category, index, 'level', parseInt(e.target.value))}
                              className="w-full px-3 py-2 border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-primary-500"
                            >
                              <option value={1}>1 - 初心者</option>
                              <option value={2}>2 - 初級</option>
                              <option value={3}>3 - 中級</option>
                              <option value={4}>4 - 上級</option>
                              <option value={5}>5 - エキスパート</option>
                            </select>
                          </div>

                          {/* 経験年数 */}
                          <div>
                            <label className="block text-sm font-medium text-gray-700 mb-1">
                              経験年数
                            </label>
                            {/* <select
                              value={skill.years || 1}
                              onChange={(e) => updateSkillInCategory(category, index, 'years', parseInt(e.target.value))}
                              className="w-full px-3 py-2 border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-primary-500"
                            >
                              <option value={0}>1年未満</option>
                              <option value={1}>1年</option>
                              <option value={2}>2年</option>
                              <option value={3}>3年</option>
                              <option value={4}>4年</option>
                              <option value={5}>5年</option>
                              <option value={6}>6年</option>
                              <option value={7}>7年</option>
                              <option value={8}>8年</option>
                              <option value={9}>9年</option>
                              <option value={10}>10年以上</option>
                            </select> */}
                            <input
                              type="number"
                              min={0.5}
                              step={0.5}
                              value={skill.years || 0.5}
                              onChange={(e) => updateSkillInCategory(category, index, 'years', parseFloat(e.target.value))}
                              className="w-full px-3 py-2 border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-primary-500"
                            />
                          </div>
                        </div>
                      </div>
                    ))
                  )}
                </div>
              )}
            </div>
          );
        })}

        <div className="flex justify-between pt-6">
          <button
            type="button"
            onClick={onBack}
            className="px-8 py-3 bg-gray-500 text-white rounded-lg hover:bg-gray-600 transition-colors font-medium"
          >
            戻る
          </button>
          <button
            type="submit"
            className="px-8 py-3 bg-primary-600 text-white rounded-lg hover:bg-primary-700 transition-colors font-medium"
          >
            次へ
          </button>
        </div>
      </form>
    </div>
  );
};

export default SkillInputForm;
