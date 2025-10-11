import React, { useState, useRef } from 'react';
import { SkillMapData } from '../types';

interface HTMLUploadPageProps {
  onUploadSuccess: (data: SkillMapData) => void;
  onBack: () => void;
}

/**
 * HTMLファイルアップロード画面コンポーネント
 * 既存のHTMLファイルをアップロードしてデータを抽出
 */
const HTMLUploadPage: React.FC<HTMLUploadPageProps> = ({ onUploadSuccess, onBack }) => {
  const [isDragging, setIsDragging] = useState(false);
  const [isUploading, setIsUploading] = useState(false);
  const [error, setError] = useState<string | null>(null);
  const fileInputRef = useRef<HTMLInputElement>(null);

  // ファイルを処理
  const handleFile = async (file: File) => {
    // ファイル形式チェック
    if (!file.name.endsWith('.html')) {
      setError('HTMLファイル(.html)を選択してください');
      return;
    }

    // ファイルサイズチェック（10MB）
    if (file.size > 10 * 1024 * 1024) {
      setError('ファイルサイズが大きすぎます（最大10MB）');
      return;
    }

    setError(null);
    setIsUploading(true);

    try {
      // FormDataを作成
      const formData = new FormData();
      formData.append('file', file);

      // バックエンドAPIにPOST
      const response = await fetch('http://localhost:5100/api/parse-html', {
        method: 'POST',
        body: formData,
      });

      if (!response.ok) {
        const errorData = await response.json();
        throw new Error(errorData.error || 'HTMLファイルの解析に失敗しました');
      }

      // データを取得
      const data: SkillMapData = await response.json();

      // 成功時のコールバック
      onUploadSuccess(data);

    } catch (err) {
      console.error('Upload error:', err);
      setError(err instanceof Error ? err.message : 'アップロード中にエラーが発生しました');
    } finally {
      setIsUploading(false);
    }
  };

  // ドラッグ&ドロップハンドラ
  const handleDragEnter = (e: React.DragEvent) => {
    e.preventDefault();
    e.stopPropagation();
    setIsDragging(true);
  };

  const handleDragLeave = (e: React.DragEvent) => {
    e.preventDefault();
    e.stopPropagation();
    setIsDragging(false);
  };

  const handleDragOver = (e: React.DragEvent) => {
    e.preventDefault();
    e.stopPropagation();
  };

  const handleDrop = (e: React.DragEvent) => {
    e.preventDefault();
    e.stopPropagation();
    setIsDragging(false);

    const files = e.dataTransfer.files;
    if (files.length > 0) {
      handleFile(files[0]);
    }
  };

  // ファイル選択ハンドラ
  const handleFileSelect = (e: React.ChangeEvent<HTMLInputElement>) => {
    const files = e.target.files;
    if (files && files.length > 0) {
      handleFile(files[0]);
    }
  };

  // ファイル選択ダイアログを開く
  const openFileDialog = () => {
    fileInputRef.current?.click();
  };

  return (
    <div className="max-w-3xl mx-auto p-6">
      <div className="mb-6">
        <h2 className="text-2xl font-bold text-gray-800">既存HTMLの読み込み</h2>
        <p className="text-sm text-gray-600 mt-2">
          生成済みのSkillMap HTMLファイルをアップロードして編集します
        </p>
      </div>

      {/* アップロードエリア */}
      <div
        className={`
          relative border-2 border-dashed rounded-2xl p-12 text-center transition-all
          ${isDragging ? 'border-primary-500 bg-primary-50' : 'border-gray-300 bg-background-lighter'}
          ${isUploading ? 'opacity-50 pointer-events-none' : 'cursor-pointer hover:border-primary-400 hover:bg-primary-50'}
        `}
        onDragEnter={handleDragEnter}
        onDragLeave={handleDragLeave}
        onDragOver={handleDragOver}
        onDrop={handleDrop}
        onClick={openFileDialog}
      >
        {/* 隠しファイル入力 */}
        <input
          ref={fileInputRef}
          type="file"
          accept=".html"
          onChange={handleFileSelect}
          className="hidden"
        />

        {isUploading ? (
          // アップロード中
          <div className="flex flex-col items-center">
            <div className="animate-spin rounded-full h-16 w-16 border-b-4 border-primary-600 mb-4"></div>
            <p className="text-lg font-medium text-gray-700">解析中...</p>
            <p className="text-sm text-gray-500 mt-2">少々お待ちください</p>
          </div>
        ) : (
          // 通常状態
          <div className="flex flex-col items-center">
            <div className="w-20 h-20 bg-primary-100 rounded-full flex items-center justify-center mb-6">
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
                  d="M7 16a4 4 0 01-.88-7.903A5 5 0 1115.9 6L16 6a5 5 0 011 9.9M15 13l-3-3m0 0l-3 3m3-3v12"
                />
              </svg>
            </div>

            <h3 className="text-xl font-semibold text-gray-800 mb-2">
              ファイルをドラッグ&ドロップ
            </h3>
            <p className="text-gray-600 mb-4">または</p>
            <button
              type="button"
              className="px-6 py-3 bg-primary-600 text-white rounded-lg hover:bg-primary-700 transition-colors font-medium"
              onClick={(e) => {
                e.stopPropagation();
                openFileDialog();
              }}
            >
              ファイルを選択
            </button>

            <p className="text-sm text-gray-500 mt-6">
              対応形式: .html（最大10MB）
            </p>
          </div>
        )}
      </div>

      {/* エラーメッセージ */}
      {error && (
        <div className="mt-6 bg-red-50 border border-red-200 rounded-lg p-4 flex items-start">
          <svg
            className="w-5 h-5 text-red-600 mr-3 flex-shrink-0 mt-0.5"
            fill="none"
            stroke="currentColor"
            viewBox="0 0 24 24"
          >
            <path
              strokeLinecap="round"
              strokeLinejoin="round"
              strokeWidth={2}
              d="M12 8v4m0 4h.01M21 12a9 9 0 11-18 0 9 9 0 0118 0z"
            />
          </svg>
          <div>
            <h4 className="text-sm font-semibold text-red-800 mb-1">エラー</h4>
            <p className="text-sm text-red-700">{error}</p>
          </div>
        </div>
      )}

      {/* 説明セクション */}
      <div className="mt-8 bg-blue-50 border border-blue-200 rounded-lg p-6">
        <h4 className="text-sm font-semibold text-blue-900 mb-3 flex items-center">
          <svg className="w-5 h-5 mr-2" fill="none" stroke="currentColor" viewBox="0 0 24 24">
            <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M13 16h-1v-4h-1m1-4h.01M21 12a9 9 0 11-18 0 9 9 0 0118 0z" />
          </svg>
          HTMLファイルについて
        </h4>
        <ul className="space-y-2 text-sm text-blue-800">
          <li className="flex items-start">
            <span className="text-blue-600 mr-2">•</span>
            <span>このアプリで生成したHTMLファイルをアップロードしてください</span>
          </li>
          <li className="flex items-start">
            <span className="text-blue-600 mr-2">•</span>
            <span>HTMLから情報を抽出して、各フォームに初期値として反映されます</span>
          </li>
          <li className="flex items-start">
            <span className="text-blue-600 mr-2">•</span>
            <span>内容を編集して、再度HTMLを生成することができます</span>
          </li>
        </ul>
      </div>

      {/* ボタン */}
      <div className="mt-8 flex justify-between">
        <button
          type="button"
          onClick={onBack}
          disabled={isUploading}
          className="px-8 py-3 bg-gray-500 text-white rounded-lg hover:bg-gray-600 transition-colors font-medium disabled:opacity-50 disabled:cursor-not-allowed"
        >
          戻る
        </button>
      </div>
    </div>
  );
};

export default HTMLUploadPage;

