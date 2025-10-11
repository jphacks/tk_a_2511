import React, { useState } from 'react';
import InformationInputForm from './components/InformationInputFrom';
import SkillInputForm from './components/SkillInputForm';
import ExperienceInputForm from './components/ExperienceInputForm';
import CompletionPage from './components/CompletionPage';
import { SkillMapData, UserInfo, Skill, Experience } from './types';

type AppState = 'informationInput' | 'skillInput' | 'experienceInput' | 'completion';

function App() {
  const [currentState, setCurrentState] = useState<AppState>('informationInput');
  const [userInfo, setUserInfo] = useState<UserInfo>({ name: '', title: '', summary: '', email: '' });
  const [skills, setSkills] = useState<Skill[]>([]);
  const [experiences, setExperiences] = useState<Experience[]>([]);

  const handleInformationNext = (data: UserInfo) => {
    setUserInfo(data);
    setCurrentState('skillInput');
  };

  const handleSkillNext = (data: Skill[]) => {
    setSkills(data);
    setCurrentState('experienceInput');
  };

  const handleExperienceNext = (data: Experience[]) => {
    setExperiences(data);
    setCurrentState('completion');
  };

  const handleBackToInformation = () => {
    setCurrentState('informationInput');
  };

  const handleBackToSkill = () => {
    setCurrentState('skillInput');
  };

  const handleBackToStart = () => {
    setCurrentState('informationInput');
    setUserInfo({ name: '', title: '', summary: '', email: '' });
    setSkills([]);
    setExperiences([]);
  };

  const getCompleteData = (): SkillMapData => ({
    userInfo,
    skills,
    experiences
  });

  return (
    <div className="min-h-screen bg-gray-100">
      <header className="bg-white shadow-sm">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
          <div className="flex justify-between items-center py-6">
            <div className="flex items-center">
              <h1 className="text-2xl font-bold text-gray-900">SkillMap Visualizer</h1>
            </div>
            <nav className="flex space-x-4">
              <div className="flex items-center space-x-2">
                <span className={`px-3 py-1 rounded-full text-xs font-medium ${
                  currentState === 'informationInput' ? 'bg-blue-500 text-white' : 
                  userInfo.name ? 'bg-green-500 text-white' : 'bg-gray-200 text-gray-600'
                }`}>
                  1. ユーザー情報
                </span>
                <span className={`px-3 py-1 rounded-full text-xs font-medium ${
                  currentState === 'skillInput' ? 'bg-blue-500 text-white' : 
                  skills.length > 0 ? 'bg-green-500 text-white' : 'bg-gray-200 text-gray-600'
                }`}>
                  2. スキル情報
                </span>
                <span className={`px-3 py-1 rounded-full text-xs font-medium ${
                  currentState === 'experienceInput' ? 'bg-blue-500 text-white' : 
                  experiences.length > 0 || currentState === 'completion' ? 'bg-green-500 text-white' : 'bg-gray-200 text-gray-600'
                }`}>
                  3. 経験情報
                </span>
              </div>
            </nav>
          </div>
        </div>
      </header>

      <main className="py-8">
        {currentState === 'informationInput' && (
          <InformationInputForm 
            initialData={userInfo} 
            onNext={handleInformationNext} 
          />
        )}

        {currentState === 'skillInput' && (
          <SkillInputForm 
            initialData={skills}
            onNext={handleSkillNext}
            onBack={handleBackToInformation}
          />
        )}

        {currentState === 'experienceInput' && (
          <ExperienceInputForm 
            initialData={experiences}
            onNext={handleExperienceNext}
            onBack={handleBackToSkill}
          />
        )}

        {currentState === 'completion' && (
          <CompletionPage 
            data={getCompleteData()}
            onBackToStart={handleBackToStart}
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
