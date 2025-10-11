import React, { useState, useCallback } from 'react';
import { SkillMapData } from '../types';

interface SkillDropzoneProps {
  onDataParsed: (data: SkillMapData) => void;
}

const SkillDropzone: React.FC<SkillDropzoneProps> = ({ onDataParsed }) => {
  const [isDragOver, setIsDragOver] = useState(false);
  const [isUploading, setIsUploading] = useState(false);
  const [error, setError] = useState<string | null>(null);

  const handleDragOver = useCallback((e: React.DragEvent) => {
    e.preventDefault();
    setIsDragOver(true);
  }, []);

  const handleDragLeave = useCallback((e: React.DragEvent) => {
    e.preventDefault();
    setIsDragOver(false);
  }, []);

  // eslint-disable-next-line react-hooks/exhaustive-deps
  const handleDrop = useCallback(async (e: React.DragEvent) => {
    e.preventDefault();
    setIsDragOver(false);
    setError(null);

    const files = Array.from(e.dataTransfer.files);
    const skillmapFile = files.find(file => file.name.endsWith('.skillmap'));

    if (!skillmapFile) {
      setError('.skillmapファイルをドロップしてください');
      return;
    }

    await uploadFile(skillmapFile);
  }, []);

  // eslint-disable-next-line react-hooks/exhaustive-deps
  const handleFileSelect = useCallback(async (e: React.ChangeEvent<HTMLInputElement>) => {
    const file = e.target.files?.[0];
    if (file) {
      setError(null);
      await uploadFile(file);
    }
  }, []);

  const uploadFile = async (file: File) => {
    setIsUploading(true);
    setError(null);

    try {
      const formData = new FormData();
      formData.append('file', file);

      const response = await fetch('http://localhost:5000/api/parse-skillmap', {
        method: 'POST',
        body: formData,
      });

      if (!response.ok) {
        const errorData = await response.json();
        throw new Error(errorData.error || 'ファイルの解析に失敗しました');
      }

      const data: SkillMapData = await response.json();
      onDataParsed(data);
    } catch (error) {
      console.error('Upload error:', error);
      setError((error as Error).message);
    } finally {
      setIsUploading(false);
    }
  };

  return (
    <div className="max-w-2xl mx-auto p-6">
      <h2 className="text-2xl font-bold text-gray-800 mb-6 text-center">スキルマップファイル解析</h2>
      
      <div
        className={`relative border-2 border-dashed rounded-lg p-8 text-center transition-colors ${
          isDragOver
            ? 'border-blue-500 bg-blue-50'
            : 'border-gray-300 hover:border-gray-400'
        } ${isUploading ? 'pointer-events-none opacity-50' : ''}`}
        onDragOver={handleDragOver}
        onDragLeave={handleDragLeave}
        onDrop={handleDrop}
      >
        {isUploading ? (
          <div className="space-y-4">
            <div className="animate-spin rounded-full h-12 w-12 border-b-2 border-blue-500 mx-auto"></div>
            <p className="text-gray-600">ファイルを解析中...</p>
          </div>
        ) : (
          <div className="space-y-4">
            <div className="text-6xl text-gray-400">📄</div>
            <div>
              <p className="text-lg font-medium text-gray-700 mb-2">
                .skillmapファイルをドラッグ＆ドロップ
              </p>
              <p className="text-gray-500 mb-4">
                または
              </p>
              <label className="inline-block px-6 py-3 bg-blue-500 text-white rounded-lg hover:bg-blue-600 cursor-pointer transition-colors">
                ファイルを選択
                <input
                  type="file"
                  accept=".skillmap"
                  onChange={handleFileSelect}
                  className="hidden"
                />
              </label>
            </div>
            <p className="text-sm text-gray-500">
              .skillmapファイルのみ対応しています
            </p>
          </div>
        )}
      </div>

      {error && (
        <div className="mt-4 p-4 bg-red-50 border border-red-200 rounded-lg">
          <div className="flex items-center">
            <div className="text-red-500 mr-2">⚠️</div>
            <p className="text-red-700">{error}</p>
          </div>
        </div>
      )}

      <div className="mt-6 text-center">
        <p className="text-sm text-gray-600">
          スキルマップファイルをアップロードすると、スキル情報が可視化されます
        </p>
      </div>
    </div>
  );
};

export default SkillDropzone;
