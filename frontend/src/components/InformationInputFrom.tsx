import React, { useState } from 'react';
import { UserInfo } from '../types';

interface InformationInputFormProps {
  initialData?: UserInfo;
  onNext: (data: UserInfo) => void;
}

const InformationInputForm: React.FC<InformationInputFormProps> = ({ initialData, onNext }) => {
  const [userInfo, setUserInfo] = useState<UserInfo>(initialData || {
    name: '',
    title: '',
    summary: '',
    email: ''
  });

  const handleSubmit = (e: React.FormEvent) => {
    e.preventDefault();
    onNext(userInfo);
  };

  return (
    <div className="max-w-4xl mx-auto p-6 bg-background-light rounded-lg shadow-lg">
      <div className="mb-6">
        <h2 className="text-2xl font-bold text-gray-800">ユーザー情報入力</h2>
        <p className="text-sm text-gray-600 mt-2">ステップ 1 / 3</p>
      </div>
      
      <form onSubmit={handleSubmit} className="space-y-6">
        <div className="bg-background-lighter p-6 rounded-lg">
          <h3 className="text-lg font-semibold text-gray-700 mb-4">基本情報</h3>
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
                className="w-full px-3 py-2 border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-primary-500"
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
                className="w-full px-3 py-2 border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-primary-500"
                placeholder="Web Developer"
              />
            </div>
          </div>
          <div className="mt-4">
            <label className="block text-sm font-medium text-gray-700 mb-2">
              メールアドレス *
            </label>
            <input
              type="email"
              required
              value={userInfo.email}
              onChange={(e) => setUserInfo({ ...userInfo, email: e.target.value })}
              className="w-full px-3 py-2 border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-blue-500"
              placeholder="example@example.com"
            />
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
              rows={4}
              placeholder="バックエンド開発が得意なデベロッパーです。PythonとTypeScriptを主に使っています。"
            />
          </div>
        </div>

        <div className="flex justify-end">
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

export default InformationInputForm;
