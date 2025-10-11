import React, { useState } from 'react';
import { SkillMapData, Skill, Project, SkillInputFormProps } from '../types';

const SkillInputForm: React.FC<SkillInputFormProps> = ({ onSubmit }) => {
  const [userInfo, setUserInfo] = useState({
    name: '',
    title: '',
    summary: ''
  });

  const [skills, setSkills] = useState<Skill[]>([
    { name: '', category: '', proficiency: 3 }
  ]);

  const [projects, setProjects] = useState<Project[]>([
    { name: '', description: '', technologiesUsed: [] }
  ]);

  const [isSubmitting, setIsSubmitting] = useState(false);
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
      const ocrRes = await fetch('http://localhost:5000/api/ocr-code-from-image', {
        method: 'POST',
        body: formData
      });
      if (!ocrRes.ok) throw new Error('OCR API 呼び出しに失敗しました');
      const { code_text } = await ocrRes.json();
      if (!code_text || !String(code_text).trim()) throw new Error('OCRでコードが抽出できませんでした');

      // 予測 API 呼び出し
      const predictRes = await fetch('http://localhost:5000/api/predict-proficiency', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ code_text })
      });
      if (!predictRes.ok) throw new Error('習熟度予測 API 呼び出しに失敗しました');
      const { language, proficiency } = await predictRes.json();
      if (!language) throw new Error('言語判定に失敗しました');

      // 既存スキルに追記（カテゴリ自動設定）
      const newSkill: Skill = { name: language, category: 'Programming Language', proficiency: Number(proficiency) || 3 };
      setSkills(prev => [...prev, newSkill]);
      alert(`自動入力: ${language} / 熟練度: ${newSkill.proficiency}`);
    } catch (err) {
      console.error(err);
      alert('キャプチャまたは解析でエラーが発生しました');
    } finally {
      setIsCapturing(false);
    }
  };

  const addSkill = () => {
    setSkills([...skills, { name: '', category: '', proficiency: 3 }]);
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

  const addProject = () => {
    setProjects([...projects, { name: '', description: '', technologiesUsed: [] }]);
  };

  const removeProject = (index: number) => {
    if (projects.length > 1) {
      setProjects(projects.filter((_, i) => i !== index));
    }
  };

  const updateProject = (index: number, field: keyof Project, value: string | string[]) => {
    const updatedProjects = projects.map((project, i) => 
      i === index ? { ...project, [field]: value } : project
    );
    setProjects(updatedProjects);
  };

  const updateProjectTechnologies = (projectIndex: number, techString: string) => {
    const technologies = techString.split(',').map(tech => tech.trim()).filter(tech => tech);
    updateProject(projectIndex, 'technologiesUsed', technologies);
  };

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    setIsSubmitting(true);

    try {
      const data: SkillMapData = {
        userInfo,
        skills: skills.filter(skill => skill.name.trim() !== ''),
        projects: projects.filter(project => project.name.trim() !== '')
      };

      const response = await fetch('http://localhost:5000/api/generate-skillmap', {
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
      a.download = 'skill.skillmap';
      document.body.appendChild(a);
      a.click();
      window.URL.revokeObjectURL(url);
      document.body.removeChild(a);

      onSubmit(data);
    } catch (error) {
      console.error('Error:', error);
      alert('エラーが発生しました: ' + (error as Error).message);
    } finally {
      setIsSubmitting(false);
    }
  };

  return (
    <div className="max-w-4xl mx-auto p-6 bg-white rounded-lg shadow-lg">
      <h2 className="text-2xl font-bold text-gray-800 mb-6">スキルマップ生成</h2>
      
      <form onSubmit={handleSubmit} className="space-y-8">
        {/* ユーザー情報 */}
        <div className="bg-gray-50 p-6 rounded-lg">
          <h3 className="text-lg font-semibold text-gray-700 mb-4">ユーザー情報</h3>
          <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
            <div>
              <label className="block text-sm font-medium text-gray-700 mb-2">
                名前 *
              </label>
              <input
                type="text"
                required
                value={userInfo.name}
                onChange={(e) => setUserInfo({ ...userInfo, name: e.target.value })}
                className="w-full px-3 py-2 border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-blue-500"
                placeholder="山田太郎"
              />
            </div>
            <div>
              <label className="block text-sm font-medium text-gray-700 mb-2">
                役職 *
              </label>
              <input
                type="text"
                required
                value={userInfo.title}
                onChange={(e) => setUserInfo({ ...userInfo, title: e.target.value })}
                className="w-full px-3 py-2 border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-blue-500"
                placeholder="Web Developer"
              />
            </div>
          </div>
          <div className="mt-4">
            <label className="block text-sm font-medium text-gray-700 mb-2">
              概要 *
            </label>
            <textarea
              required
              value={userInfo.summary}
              onChange={(e) => setUserInfo({ ...userInfo, summary: e.target.value })}
              className="w-full px-3 py-2 border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-blue-500"
              rows={3}
              placeholder="バックエンド開発が得意なデベロッパーです。PythonとTypeScriptを主に使っています。"
            />
          </div>
        </div>

        {/* スキル情報 */}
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
                    <option value="Framework/Library">フレームワーク/ライブラリ</option>
                    <option value="Tool">ツール</option>
                    {/* <option value="Database">データベース</option> */}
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
                    value={skill.proficiency}
                    onChange={(e) => updateSkill(index, 'proficiency', parseInt(e.target.value))}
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

        {/* プロジェクト情報 */}
        <div className="bg-gray-50 p-6 rounded-lg">
          <div className="flex justify-between items-center mb-4">
            <h3 className="text-lg font-semibold text-gray-700">プロジェクト情報</h3>
            <button
              type="button"
              onClick={addProject}
              className="px-4 py-2 bg-green-500 text-white rounded-md hover:bg-green-600 transition-colors"
            >
              プロジェクト追加
            </button>
          </div>
          
          {projects.map((project, index) => (
            <div key={index} className="bg-white p-4 rounded-md mb-4 border">
              <div className="flex justify-between items-center mb-3">
                <span className="text-sm font-medium text-gray-600">プロジェクト {index + 1}</span>
                {projects.length > 1 && (
                  <button
                    type="button"
                    onClick={() => removeProject(index)}
                    className="text-red-500 hover:text-red-700 text-sm"
                  >
                    削除
                  </button>
                )}
              </div>
              
              <div className="space-y-4">
                <div>
                  <label className="block text-sm font-medium text-gray-700 mb-1">
                    プロジェクト名 *
                  </label>
                  <input
                    type="text"
                    required
                    value={project.name}
                    onChange={(e) => updateProject(index, 'name', e.target.value)}
                    className="w-full px-3 py-2 border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-blue-500"
                    placeholder="スキルマップ可視化ツール"
                  />
                </div>
                <div>
                  <label className="block text-sm font-medium text-gray-700 mb-1">
                    説明 *
                  </label>
                  <textarea
                    required
                    value={project.description}
                    onChange={(e) => updateProject(index, 'description', e.target.value)}
                    className="w-full px-3 py-2 border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-blue-500"
                    rows={2}
                    placeholder="本プロジェクト。PythonとReactを用いて開発。"
                  />
                </div>
                <div>
                  <label className="block text-sm font-medium text-gray-700 mb-1">
                    使用技術（カンマ区切り）
                  </label>
                  <input
                    type="text"
                    value={project.technologiesUsed.join(', ')}
                    onChange={(e) => updateProjectTechnologies(index, e.target.value)}
                    className="w-full px-3 py-2 border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-blue-500"
                    placeholder="Python, Flask, React, TypeScript, TailwindCSS"
                  />
                </div>
              </div>
            </div>
          ))}
        </div>

        {/* 送信ボタン */}
        <div className="flex justify-center">
          <button
            type="submit"
            disabled={isSubmitting}
            className="px-8 py-3 bg-blue-600 text-white rounded-lg hover:bg-blue-700 disabled:bg-gray-400 disabled:cursor-not-allowed transition-colors font-medium"
          >
            {isSubmitting ? '生成中...' : 'スキルマップファイルを生成'}
          </button>
        </div>
      </form>
    </div>
  );
};

export default SkillInputForm;
