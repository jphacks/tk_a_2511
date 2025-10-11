import React, { useState } from 'react';
import StartPage from './components/StartPage';
import HTMLUploadPage from './components/HTMLUploadPage';
import InformationInputForm from './components/InformationInputFrom';
import SkillInputForm from './components/SkillInputForm';
import ExperienceInputForm from './components/ExperienceInputForm';
import CompletionPage from './components/CompletionPage';
import { SkillMapData, Profile, Skill, Experience } from './types';

type AppState = 'start' | 'htmlUpload' | 'informationInput' | 'skillInput' | 'experienceInput' | 'completion';

function App() {
  const [currentState, setCurrentState] = useState<AppState>('start');
  const [profile, setProfile] = useState<Profile>({ name: '', title: '', summary: '', email: '' });
  const [skills, setSkills] = useState<Skill[]>([]);
  const [experiences, setExperiences] = useState<Experience[]>([]);

  // 開始画面のハンドラ
  const handleNewCreate = () => {
    setCurrentState('informationInput');
  };

  const handleEditExisting = () => {
    setCurrentState('htmlUpload');
  };

  // HTMLアップロード成功時のハンドラ
  const handleUploadSuccess = (data: SkillMapData) => {
    setProfile(data.profile);
    setSkills(data.skills);
    setExperiences(data.experiences);
    setCurrentState('informationInput');
  };

  const handleBackToStart = () => {
    setCurrentState('start');
    setProfile({ name: '', title: '', summary: '', email: '' });
    setSkills([]);
    setExperiences([]);
  };

  const handleInformationNext = (data: Profile) => {
    setProfile(data);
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

  const getCompleteData = (): SkillMapData => ({
    profile,
    skills,
    experiences
  });

  return (
    <div className="min-h-screen bg-background-lighter">
      <header className="bg-primary-600 shadow-lg">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
          <div className="flex justify-between items-center py-6">
            <div className="flex items-center">
              <h1 className="text-2xl font-bold text-white">SkillMap Visualizer</h1>
            </div>
            {currentState !== 'start' && currentState !== 'htmlUpload' && (
              <nav className="flex space-x-4">
                <div className="flex items-center space-x-2">
                  <span className={`px-3 py-1 rounded-full text-xs font-medium ${
                    currentState === 'informationInput' ? 'bg-background-lighter text-primary-700 border border-primary-200' : 
                    profile.name ? 'bg-secondary-500 text-white' : 'bg-primary-800 bg-opacity-50 text-primary-100'
                  }`}>
                    1. ユーザー情報
                  </span>
                  <span className={`px-3 py-1 rounded-full text-xs font-medium ${
                    currentState === 'skillInput' ? 'bg-background-lighter text-primary-700 border border-primary-200' : 
                    skills.length > 0 ? 'bg-secondary-500 text-white' : 'bg-primary-800 bg-opacity-50 text-primary-100'
                  }`}>
                    2. スキル情報
                  </span>
                  <span className={`px-3 py-1 rounded-full text-xs font-medium ${
                    currentState === 'experienceInput' ? 'bg-background-lighter text-primary-700 border border-primary-200' : 
                    experiences.length > 0 || currentState === 'completion' ? 'bg-secondary-500 text-white' : 'bg-primary-800 bg-opacity-50 text-primary-100'
                  }`}>
                    3. 経験情報
                  </span>
                </div>
              </nav>
            )}
          </div>
        </div>
      </header>

      <main className="py-8">
        {currentState === 'start' && (
          <StartPage 
            onNewCreate={handleNewCreate}
            onEditExisting={handleEditExisting}
          />
        )}

        {currentState === 'htmlUpload' && (
          <HTMLUploadPage 
            onUploadSuccess={handleUploadSuccess}
            onBack={handleBackToStart}
          />
        )}

        {currentState === 'informationInput' && (
          <InformationInputForm 
            initialData={profile} 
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

      <footer className="bg-accent-400 border-t border-accent-500">
        <div className="max-w-7xl mx-auto py-4 px-4 sm:px-6 lg:px-8">
          <p className="text-center text-sm text-white opacity-90">
            SkillMap Visualizer - スキル情報を可視化するWebアプリケーション
          </p>
        </div>
      </footer>
    </div>
  );
}

export default App;
