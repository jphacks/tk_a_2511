import React, { useState } from 'react';
import { SkillMapData } from '../types';

interface CompletionPageProps {
  data: SkillMapData;
  onBackToStart: () => void;
}

const CompletionPage: React.FC<CompletionPageProps> = ({ data, onBackToStart }) => {
  const [isSubmitting, setIsSubmitting] = useState(false);

  const handleDownload = async () => {
    setIsSubmitting(true);
    try {
      const response = await fetch('http://localhost:5100/api/generate-html-profile', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify(data),
      });

      if (!response.ok) {
        throw new Error('ファイル生成に失敗しました');
      }

      // ファイルをダウンロード
      const blob = await response.blob();
      const url = window.URL.createObjectURL(blob);
      const a = document.createElement('a');
      a.href = url;
      a.download = 'skill.html';
      document.body.appendChild(a);
      a.click();
      window.URL.revokeObjectURL(url);
      document.body.removeChild(a);

      alert('HTMLプロフィールファイルが生成されました！');
    } catch (error) {
      console.error('Error:', error);
      alert('エラーが発生しました: ' + (error as Error).message);
    } finally {
      setIsSubmitting(false);
    }
  };

  return (
    <div className="max-w-4xl mx-auto p-6 bg-background-light rounded-lg shadow-lg">
      <div className="text-center mb-8">
        <div className="mb-4">
          <svg className="mx-auto h-16 w-16 text-secondary-500" fill="none" stroke="currentColor" viewBox="0 0 24 24">
            <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M9 12l2 2 4-4m6 2a9 9 0 11-18 0 9 9 0 0118 0z" />
          </svg>
        </div>
        <h2 className="text-3xl font-bold text-gray-800 mb-2">入力完了</h2>
        <p className="text-gray-600">すべての情報の入力が完了しました。</p>
      </div>

      <div className="bg-background-lighter p-6 rounded-lg mb-6">
        <h3 className="text-lg font-semibold text-gray-700 mb-4">入力内容の確認</h3>
        
        <div className="mb-4">
          <h4 className="font-medium text-gray-700 mb-2">ユーザー情報</h4>
          <div className="bg-background-lighter p-4 rounded border">
            <p><span className="font-medium">名前:</span> {data.profile.name}</p>
            <p><span className="font-medium">メールアドレス:</span> {data.profile.email}</p>
            <p><span className="font-medium">役職:</span> {data.profile.title}</p>
            <p><span className="font-medium">概要:</span> {data.profile.summary}</p>
          </div>
        </div>

        <div className="mb-4">
          <h4 className="font-medium text-gray-700 mb-2">スキル情報 ({data.skills.length}件)</h4>
          <div className="bg-background-lighter p-4 rounded border space-y-2">
            {data.skills.map((skill, index) => (
              <div key={index} className="py-2 border-b last:border-b-0">
                <div className="flex justify-between items-start">
                  <div>
                    <span className="font-medium text-gray-800">{skill.name}</span>
                    <span className="ml-2 text-xs px-2 py-1 bg-gray-100 text-gray-600 rounded">
                      {skill.category}
                    </span>
                  </div>
                  <div className="text-sm text-gray-600 text-right">
                    <div>レベル: {skill.level}/5</div>
                    <div className="text-xs text-gray-500 mt-1">
                      経験: {skill.years === 0 ? '1年未満' : skill.years === 10 ? '10年以上' : `${skill.years}年`}
                    </div>
                  </div>
                </div>
              </div>
            ))}
          </div>
        </div>

        <div>
          <h4 className="font-medium text-gray-700 mb-2">経験情報 ({data.experiences?.length || 0}件)</h4>
          <div className="bg-background-lighter p-4 rounded border space-y-2">
            {data.experiences && data.experiences.length > 0 ? (
              data.experiences.map((experience, index) => (
                <div key={index} className="py-3 border-b last:border-b-0">
                  <div className="flex items-center gap-2 mb-2">
                    <span className="inline-block px-2 py-1 bg-primary-100 text-primary-800 text-xs font-medium rounded">
                      {experience.experienceType}
                    </span>
                    <span className="font-medium text-gray-800">{experience.title}</span>
                  </div>
                  {experience.periodStart && experience.periodEnd && (
                    <p className="text-sm text-gray-600 mb-1">
                      <span className="font-medium">期間:</span> {experience.periodStart} - {experience.periodEnd}
                    </p>
                  )}
                  {/* {experience.organization && (
                    <p className="text-sm text-gray-600 mb-1">
                      <span className="font-medium">組織:</span> {experience.organization}
                    </p>
                  )} */}
                  <p className="text-sm text-gray-600">{experience.description}</p>
                </div>
              ))
            ) : (
              <p className="text-gray-500">経験情報は入力されていません</p>
            )}
          </div>
        </div>
      </div>

      <div className="flex justify-center space-x-4">
        <button
          onClick={onBackToStart}
          className="px-8 py-3 bg-gray-500 text-white rounded-lg hover:bg-gray-600 transition-colors font-medium"
        >
          最初に戻る
        </button>
        <button
          onClick={handleDownload}
          disabled={isSubmitting}
          className="px-8 py-3 bg-primary-600 text-white rounded-lg hover:bg-primary-700 disabled:bg-gray-400 disabled:cursor-not-allowed transition-colors font-medium"
        >
          {isSubmitting ? 'ファイル生成中...' : 'HTMLプロフィールファイルをダウンロード'}
        </button>
      </div>
    </div>
  );
};

export default CompletionPage;

