import React, { useState } from 'react';
import { Experience } from '../types';
import TagInput from './TagInput';
import { getRecommendedTagsForExperience, ALL_TAGS } from '../data/tags';
import { ALL_SKILL_NAMES } from '../data/skills';

interface ExperienceInputFormProps {
  initialData?: Experience[];
  onNext: (data: Experience[]) => void;
  onBack: () => void;
}

// 経験の種類ごとの詳細オプション
const experienceDetailsMap: { [key: string]: string[] } = {
  '長期インターン': ['FUJIFILM', 'SoftBank', 'dip', 'Rakuten', 'CyberAgent', 'LINE', 'Mercari', 'DeNA', 'その他'],
  'ハッカソン': ['JPHACKS', 'HACKU', 'SpoLab', 'OpenHack', 'Junction', 'その他'],
  '講義': ['情報工学', 'データサイエンス', 'AI・機械学習', 'Web開発', 'モバイル開発', 'セキュリティ', 'その他'],
  '留学': ['アメリカ', 'イギリス', 'カナダ', 'オーストラリア', 'ドイツ', 'フランス', '中国', '韓国', 'その他'],
  '資格取得': ['情報処理技術者', 'AWS認定', 'TOEIC', 'TOEFL', 'Google認定', 'Microsoft認定', 'その他'],
  '研究活動': ['学部研究', '修士研究', '博士研究', '共同研究', 'その他'],
};

const ExperienceInputForm: React.FC<ExperienceInputFormProps> = ({ initialData, onNext, onBack }) => {
  const [experiences, setExperiences] = useState<Experience[]>(initialData && initialData.length > 0 ? initialData : [
    { experienceType: '', title: '', description: '', periodStart: '', periodEnd: '', tags: [] }
  ]);

  const addExperience = () => {
    setExperiences([...experiences, { experienceType: '', title: '', description: '', periodStart: '', periodEnd: '', tags: [] }]);
  };

  const removeExperience = (index: number) => {
    if (experiences.length > 1) {
      setExperiences(experiences.filter((_, i) => i !== index));
    }
  };

  const updateExperience = (index: number, field: keyof Experience, value: string | string[]) => {
    const updatedExperiences = experiences.map((exp, i) => {
      if (i === index) {
        // 経験の種類が変更されたら、タイトルをリセット
        if (field === 'experienceType') {
          return { ...exp, [field]: value as string, title: '' };
        }
        return { ...exp, [field]: value };
      }
      return exp;
    });
    setExperiences(updatedExperiences);
  };

  const handleSubmit = (e: React.FormEvent) => {
    e.preventDefault();
    const validExperiences = experiences.filter(exp => exp.experienceType.trim() !== '');
    onNext(validExperiences);
  };

  return (
    <div className="max-w-4xl mx-auto p-6 bg-background-light rounded-lg shadow-lg">
      <div className="mb-6">
        <h2 className="text-2xl font-bold text-gray-800">経験情報入力</h2>
        <p className="text-sm text-gray-600 mt-2">ステップ 3 / 3</p>
      </div>
      
      <form onSubmit={handleSubmit} className="space-y-6">
        <div className="bg-background-lighter p-6 rounded-lg">
          <div className="flex justify-between items-center mb-4">
            <h3 className="text-lg font-semibold text-gray-700">経験情報</h3>
            <button
              type="button"
              onClick={addExperience}
              className="px-4 py-2 bg-secondary-600 text-white rounded-md hover:bg-secondary-700 transition-colors"
            >
              経験追加
            </button>
          </div>
          
          {experiences.map((experience, index) => (
            <div key={index} className="bg-background-lighter p-4 rounded-md mb-4 border">
              <div className="flex justify-between items-center mb-3">
                <span className="text-sm font-medium text-gray-600">経験 {index + 1}</span>
                {experiences.length > 1 && (
                  <button
                    type="button"
                    onClick={() => removeExperience(index)}
                    className="text-gray-500 hover:text-gray-700 text-sm"
                  >
                    削除
                  </button>
                )}
              </div>
              
              <div className="space-y-4">
                {/* 1. 経験の種類 */}
                <div>
                  <label className="block text-sm font-medium text-gray-700 mb-1">
                    経験の種類 *
                  </label>
                  <select
                    required
                    value={experience.experienceType}
                    onChange={(e) => updateExperience(index, 'experienceType', e.target.value)}
                    className="w-full px-3 py-2 border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-blue-500"
                  >
                    <option value="">選択してください</option>
                    <option value="長期インターン">長期インターン</option>
                    <option value="ハッカソン">ハッカソン</option>
                    <option value="講義">講義</option>
                    <option value="留学">留学</option>
                    <option value="資格取得">資格取得</option>
                    <option value="研究活動">研究活動</option>
                  </select>
                </div>

                {/* 2. タイトル（経験の種類が選択されたら表示） */}
                {experience.experienceType && (
                  <div>
                    <label className="block text-sm font-medium text-gray-700 mb-1">
                      {experience.experienceType === '長期インターン' && '企業名 *'}
                      {experience.experienceType === 'ハッカソン' && 'ハッカソン名 *'}
                      {experience.experienceType === '講義' && '講義名 *'}
                      {experience.experienceType === '留学' && '国 *'}
                      {experience.experienceType === '資格取得' && '資格名 *'}
                      {experience.experienceType === '研究活動' && '研究内容 *'}
                    </label>
                    <select
                      required
                      value={experience.title}
                      onChange={(e) => updateExperience(index, 'title', e.target.value)}
                      className="w-full px-3 py-2 border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-primary-500"
                    >
                      <option value="">選択してください</option>
                      {experienceDetailsMap[experience.experienceType]?.map((option) => (
                        <option key={option} value={option}>
                          {option}
                        </option>
                      ))}
                    </select>
                  </div>
                )}

                {/* 3. 期間 */}
                {experience.experienceType && experience.title && (
                  <div>
                    <label className="block text-sm font-medium text-gray-700 mb-1">
                      期間 *
                    </label>
                    {/* <input
                      type="text"
                      required
                      value={experience.period}
                      onChange={(e) => updateExperience(index, 'period', e.target.value)}
                      className="w-full px-3 py-2 border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-primary-500"
                      placeholder="2023年4月 - 2024年3月"
                    /> */}
                    <div className="flex items-center">
                      <input
                        type="month"
                        required
                        value={experience.periodStart}
                        onChange={(e) => updateExperience(index, 'periodStart', e.target.value)}
                        className="w-full px-3 py-2 border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-primary-500"
                      />
                      <span className="mx-2">~</span>
                      <input
                        type="month"
                        required
                        value={experience.periodEnd}
                        onChange={(e) => updateExperience(index, 'periodEnd', e.target.value)}
                        className="w-full px-3 py-2 border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-primary-500"
                      />
                    </div>
                  </div>
                )}

                {/* 4. 組織名 */}
                {/* {experience.experienceType && experience.title && (
                  <div>
                    <label className="block text-sm font-medium text-gray-700 mb-1">
                      組織名
                    </label>
                    <input
                      type="text"
                      value={experience.organization}
                      onChange={(e) => updateExperience(index, 'organization', e.target.value)}
                      className="w-full px-3 py-2 border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-primary-500"
                      placeholder="所属組織や大学名など"
                    />
                  </div>
                )} */}

                {/* 5. 概要 */}
                {experience.experienceType && experience.title && (
                  <div>
                    <label className="block text-sm font-medium text-gray-700 mb-1">
                      概要 *
                    </label>
                    <textarea
                      required
                      value={experience.description}
                      onChange={(e) => updateExperience(index, 'description', e.target.value)}
                      className="w-full px-3 py-2 border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-primary-500"
                      rows={3}
                      placeholder={`${experience.experienceType}での経験について詳しく記入してください...`}
                    />
                  </div>
                )}

                {/* 6. タグ */}
                {experience.experienceType && experience.title && (
                  <div>
                    <label className="block text-sm font-medium text-gray-700 mb-1">
                      関連タグ
                    </label>
                    <TagInput
                      tags={experience.tags || []}
                      suggestions={
                        experience.experienceType 
                          ? getRecommendedTagsForExperience(experience.experienceType, ALL_SKILL_NAMES)
                          : [...ALL_SKILL_NAMES, ...ALL_TAGS].sort()
                      }
                      onChange={(newTags) => updateExperience(index, 'tags', newTags)}
                      placeholder="使用した技術やスキルを追加..."
                    />
                    <p className="mt-1 text-xs text-gray-500">
                      スキル名（Python, React など）や関連タグを追加すると、生成されるHTMLで自動的に紐付けられます
                    </p>
                  </div>
                )}
              </div>
            </div>
          ))}
        </div>

        <div className="flex justify-between">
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
            完了
          </button>
        </div>
      </form>
    </div>
  );
};

export default ExperienceInputForm;
