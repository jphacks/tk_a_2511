import React, { useState } from 'react';
import SkillInputForm from './components/SkillInputForm';
import SkillDropzone from './components/SkillDropzone';
import SkillVisualizer from './components/SkillVisualizer';
import { SkillMapData } from './types';

type AppState = 'input' | 'dropzone' | 'visualize';

function App() {
  const [currentState, setCurrentState] = useState<AppState>('input');
  const [parsedData, setParsedData] = useState<SkillMapData | null>(null);

  const handleDataParsed = (data: SkillMapData) => {
    setParsedData(data);
    setCurrentState('visualize');
  };

  const handleBackToInput = () => {
    setCurrentState('input');
    setParsedData(null);
  };

  const handleBackToDropzone = () => {
    setCurrentState('dropzone');
    setParsedData(null);
  };

  return (
    <div className="min-h-screen bg-gray-100">
      <header className="bg-white shadow-sm">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
          <div className="flex justify-between items-center py-6">
            <div className="flex items-center">
              <h1 className="text-2xl font-bold text-gray-900">SkillMap Visualizer</h1>
            </div>
            <nav className="flex space-x-4">
              <button
                onClick={() => setCurrentState('input')}
                className={`px-3 py-2 rounded-md text-sm font-medium transition-colors ${
                  currentState === 'input'
                    ? 'bg-blue-100 text-blue-700'
                    : 'text-gray-500 hover:text-gray-700'
                }`}
              >
                スキル入力
              </button>
              <button
                onClick={() => setCurrentState('dropzone')}
                className={`px-3 py-2 rounded-md text-sm font-medium transition-colors ${
                  currentState === 'dropzone'
                    ? 'bg-blue-100 text-blue-700'
                    : 'text-gray-500 hover:text-gray-700'
                }`}
              >
                ファイル解析
              </button>
            </nav>
          </div>
        </div>
      </header>

      <main className="py-8">
        {currentState === 'input' && (
          <SkillInputForm onSubmit={(data) => {
            console.log('Generated data:', data);
            alert('スキルマップファイルが生成されました！');
          }} />
        )}
        
        {currentState === 'dropzone' && (
          <SkillDropzone onDataParsed={handleDataParsed} />
        )}
        
        {currentState === 'visualize' && parsedData && (
          <SkillVisualizer 
            data={parsedData} 
            onBack={currentState === 'visualize' ? handleBackToDropzone : handleBackToInput}
          />
        )}
      </main>

      <footer className="bg-white border-t">
        <div className="max-w-7xl mx-auto py-4 px-4 sm:px-6 lg:px-8">
          <p className="text-center text-sm text-gray-500">
            SkillMap Visualizer - スキル情報を可視化するWebアプリケーション
          </p>
        </div>
      </footer>
    </div>
  );
}

export default App;
