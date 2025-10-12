import React from 'react';

interface StartPageProps {
  onNewCreate: () => void;
  onEditExisting: () => void;
}

/**
 * 開始画面コンポーネント
 * 新規作成 or 既存HTML編集を選択
 */
const StartPage: React.FC<StartPageProps> = ({ onNewCreate, onEditExisting }) => {
  return (
    <div className="min-h-[70vh] flex items-center justify-center">
      <div className="max-w-2xl w-full mx-auto p-8">
        {/* タイトルセクション */}
        <div className="text-center mb-12">
          <img 
            src="/openme_logo.png" 
            alt="OPENME" 
            className="h-40 mx-auto mb-4"
          />
          <p className="text-lg text-gray-600">
            簡単・便利にプロフィールを伝えるメディアを生成
          </p>
        </div>

        {/* 選択肢カード */}
        <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
          {/* 新規作成カード */}
          <button
            onClick={onNewCreate}
            className="group bg-white rounded-2xl p-8 shadow-lg hover:shadow-2xl transition-all duration-300 border-2 border-transparent hover:border-primary-500 text-left"
          >
            <div className="flex flex-col items-center text-center">
              <div className="w-20 h-20 bg-primary-100 rounded-full flex items-center justify-center mb-6 group-hover:bg-primary-200 transition-colors">
                <svg 
                  className="w-10 h-10 text-primary-600" 
                  fill="none" 
                  stroke="currentColor" 
                  viewBox="0 0 24 24"
                >
                  <path 
                    strokeLinecap="round" 
                    strokeLinejoin="round" 
                    strokeWidth={2} 
                    d="M12 4v16m8-8H4" 
                  />
                </svg>
              </div>
              <h2 className="text-2xl font-bold text-gray-800 mb-3">
                新規作成
              </h2>
              <p className="text-gray-600 text-sm leading-relaxed">
                ゼロからスキルプロフィールを作成します。
                情報、スキル、経験を順番に入力してください。
              </p>
            </div>
            <div className="mt-6 flex items-center justify-center text-primary-600 font-medium group-hover:translate-x-1 transition-transform">
              始める
              <svg className="w-5 h-5 ml-2" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M9 5l7 7-7 7" />
              </svg>
            </div>
          </button>

          {/* 既存HTML編集カード */}
          <button
            onClick={onEditExisting}
            className="group bg-white rounded-2xl p-8 shadow-lg hover:shadow-2xl transition-all duration-300 border-2 border-transparent hover:border-secondary-500 text-left"
          >
            <div className="flex flex-col items-center text-center">
              <div className="w-20 h-20 bg-secondary-100 rounded-full flex items-center justify-center mb-6 group-hover:bg-secondary-200 transition-colors">
                <svg 
                  className="w-10 h-10 text-secondary-600" 
                  fill="none" 
                  stroke="currentColor" 
                  viewBox="0 0 24 24"
                >
                  <path 
                    strokeLinecap="round" 
                    strokeLinejoin="round" 
                    strokeWidth={2} 
                    d="M11 5H6a2 2 0 00-2 2v11a2 2 0 002 2h11a2 2 0 002-2v-5m-1.414-9.414a2 2 0 112.828 2.828L11.828 15H9v-2.828l8.586-8.586z" 
                  />
                </svg>
              </div>
              <h2 className="text-2xl font-bold text-gray-800 mb-3">
                既存HTMLを編集
              </h2>
              <p className="text-gray-600 text-sm leading-relaxed">
                既に生成したHTMLファイルを読み込んで編集します。
                内容を更新して再度HTMLを生成できます。
              </p>
            </div>
            <div className="mt-6 flex items-center justify-center text-secondary-600 font-medium group-hover:translate-x-1 transition-transform">
              アップロード
              <svg className="w-5 h-5 ml-2" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M9 5l7 7-7 7" />
              </svg>
            </div>
          </button>
        </div>

        {/* 補足情報 */}
        <div className="mt-12 bg-background-lighter rounded-xl p-6 border border-gray-200">
          <h3 className="text-sm font-semibold text-gray-700 mb-3 flex items-center">
            <svg className="w-5 h-5 mr-2 text-primary-600" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M13 16h-1v-4h-1m1-4h.01M21 12a9 9 0 11-18 0 9 9 0 0118 0z" />
            </svg>
            このアプリについて
          </h3>
          <ul className="space-y-2 text-sm text-gray-600">
            <li className="flex items-start">
              <span className="text-primary-600 mr-2">•</span>
              <span>インタラクティブなスキルプロフィールHTMLを生成できます</span>
            </li>
            <li className="flex items-start">
              <span className="text-primary-600 mr-2">•</span>
              <span>生成したHTMLはスタンドアロンで動作し、共有や配布が簡単です</span>
            </li>
            <li className="flex items-start">
              <span className="text-primary-600 mr-2">•</span>
              <span>タグ機能でスキルと経験を自動的に紐付けます</span>
            </li>
          </ul>
        </div>
      </div>
    </div>
  );
};

export default StartPage;

