import React, { useState } from 'react';
import { Skill } from '../types';

interface SkillInputFormProps {
  initialData?: Skill[];
  onNext: (data: Skill[]) => void;
  onBack: () => void;
}

const SkillInputForm: React.FC<SkillInputFormProps> = ({ initialData, onNext, onBack }) => {
  const [skills, setSkills] = useState<Skill[]>(initialData && initialData.length > 0 ? initialData : [
    { name: '', category: '', level: 3, years: 0, tags: [] }
  ]);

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

      // 既存スキルに追記（カテゴリ自動設定）
      const newSkill: Skill = { name: language, category: 'Programming Language', level: Number(proficiency) || 3, years: 0, tags: [] };
      setSkills(prev => [...prev, newSkill]);
      alert(`自動入力: ${language} / 熟練度: ${newSkill.level}`);
    } catch (err) {
      console.error(err);
      alert('キャプチャまたは解析でエラーが発生しました');
    } finally {
      setIsCapturing(false);
    }
  };

  const addSkill = () => {
    setSkills([...skills, { name: '', category: '', level: 3, years: 0, tags: [] }]);
  };

  const removeSkill = (index: number) => {
    if (skills.length > 1) {
      setSkills(skills.filter((_, i) => i !== index));
    }
  };

  const updateSkill = (index: number, field: keyof Skill, value: string | number) => {
    const updatedSkills = skills.map((skill, i) => 
      i === index ? { ...skill, [field]: value } : skill
    );
    setSkills(updatedSkills);
  };

  const handleSubmit = (e: React.FormEvent) => {
    e.preventDefault();
    const validSkills = skills.filter(skill => skill.name.trim() !== '');
    if (validSkills.length === 0) {
      alert('少なくとも1つのスキルを入力してください');
      return;
    }
    onNext(validSkills);
  };

  return (
    <div className="max-w-4xl mx-auto p-6 bg-white rounded-lg shadow-lg">
      <div className="mb-6">
        <h2 className="text-2xl font-bold text-gray-800">スキル情報入力</h2>
        <p className="text-sm text-gray-600 mt-2">ステップ 2 / 3</p>
      </div>
      
      <form onSubmit={handleSubmit} className="space-y-6">
        <div className="bg-gray-50 p-6 rounded-lg">
          <div className="flex justify-between items-center mb-4">
            <h3 className="text-lg font-semibold text-gray-700">スキル情報</h3>
            <button
              type="button"
              onClick={addSkill}
              className="px-4 py-2 bg-blue-500 text-white rounded-md hover:bg-blue-600 transition-colors"
            >
              スキル追加
            </button>
          </div>

          <div className="mb-4">
            <button
              type="button"
              onClick={captureAndAutoFill}
              disabled={isCapturing}
              className="px-4 py-2 bg-purple-600 text-white rounded-md hover:bg-purple-700 disabled:bg-gray-400 transition-colors"
            >
              {isCapturing ? '解析中...' : 'キャプチャしてスキルを自動入力'}
            </button>
          </div>
          
          {skills.map((skill, index) => (
            <div key={index} className="bg-white p-4 rounded-md mb-4 border">
              <div className="flex justify-between items-center mb-3">
                <span className="text-sm font-medium text-gray-600">スキル {index + 1}</span>
                {skills.length > 1 && (
                  <button
                    type="button"
                    onClick={() => removeSkill(index)}
                    className="text-red-500 hover:text-red-700 text-sm"
                  >
                    削除
                  </button>
                )}
              </div>
              
              <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
                <div>
                  <label className="block text-sm font-medium text-gray-700 mb-1">
                    スキル名 *
                  </label>
                  <input
                    type="text"
                    required
                    value={skill.name}
                    onChange={(e) => updateSkill(index, 'name', e.target.value)}
                    className="w-full px-3 py-2 border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-blue-500"
                    placeholder="Python"
                  />
                </div>
                <div>
                  <label className="block text-sm font-medium text-gray-700 mb-1">
                    カテゴリ *
                  </label>
                  <select
                    required
                    value={skill.category}
                    onChange={(e) => updateSkill(index, 'category', e.target.value)}
                    className="w-full px-3 py-2 border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-blue-500"
                  >
                    <option value="">選択してください</option>
                    <option value="Programming Language">プログラミング言語</option>
                    <option value="Natural Language">自然言語</option>
                    <option value="Framework/Library">フレームワーク/ライブラリ</option>
                    <option value="Tool">ツール</option>
                    <option value="Cloud">クラウド</option>
                    <option value="Other">その他</option>
                  </select>
                </div>
                <div>
                  <label className="block text-sm font-medium text-gray-700 mb-1">
                    習熟度 *
                  </label>
                  <select
                    required
                    value={skill.level}
                    onChange={(e) => updateSkill(index, 'level', parseInt(e.target.value))}
                    className="w-full px-3 py-2 border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-blue-500"
                  >
                    <option value={1}>1 - 初心者</option>
                    <option value={2}>2 - 初級</option>
                    <option value={3}>3 - 中級</option>
                    <option value={4}>4 - 上級</option>
                    <option value={5}>5 - エキスパート</option>
                  </select>
                </div>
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
            className="px-8 py-3 bg-blue-600 text-white rounded-lg hover:bg-blue-700 transition-colors font-medium"
          >
            次へ
          </button>
        </div>
      </form>
    </div>
  );
};

export default SkillInputForm;
