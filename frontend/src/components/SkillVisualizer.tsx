import React from 'react';
import { BarChart, Bar, XAxis, YAxis, CartesianGrid, Tooltip, ResponsiveContainer, PieChart, Pie, Cell } from 'recharts';
import { SkillMapData } from '../types';

interface SkillVisualizerProps {
  data: SkillMapData;
  onBack: () => void;
}

const SkillVisualizer: React.FC<SkillVisualizerProps> = ({ data, onBack }) => {
  // スキルデータをチャート用に変換
  const skillChartData = data.skills.map(skill => ({
    name: skill.name,
    proficiency: skill.proficiency,
    category: skill.category
  }));

  // カテゴリ別の集計
  const categoryData = data.skills.reduce((acc, skill) => {
    const existing = acc.find(item => item.name === skill.category);
    if (existing) {
      existing.value += 1;
    } else {
      acc.push({ name: skill.category, value: 1 });
    }
    return acc;
  }, [] as { name: string; value: number }[]);


  // 習熟度の色分け
  const getProficiencyColor = (proficiency: number) => {
    const colors = ['#ef4444', '#f97316', '#eab308', '#22c55e', '#3b82f6'];
    return colors[proficiency - 1] || '#6b7280';
  };

  // カテゴリの色分け
  const COLORS = ['#3b82f6', '#10b981', '#f59e0b', '#ef4444', '#8b5cf6', '#06b6d4'];

  return (
    <div className="max-w-6xl mx-auto p-6">
      <div className="flex justify-between items-center mb-6">
        <h1 className="text-3xl font-bold text-gray-800">スキルマップ可視化</h1>
        <button
          onClick={onBack}
          className="px-4 py-2 bg-gray-500 text-white rounded-lg hover:bg-gray-600 transition-colors"
        >
          戻る
        </button>
      </div>

      {/* ユーザー情報 */}
      <div className="bg-gradient-to-r from-blue-500 to-purple-600 text-white p-6 rounded-lg mb-8">
        <h2 className="text-2xl font-bold mb-2">{data.userInfo.name}</h2>
        <p className="text-xl mb-4">{data.userInfo.title}</p>
        <p className="text-blue-100">{data.userInfo.summary}</p>
      </div>

      <div className="grid grid-cols-1 lg:grid-cols-2 gap-8 mb-8">
        {/* スキル習熟度チャート */}
        <div className="bg-white p-6 rounded-lg shadow-lg">
          <h3 className="text-xl font-semibold text-gray-800 mb-4">スキル習熟度</h3>
          <div className="h-80">
            <ResponsiveContainer width="100%" height="100%">
              <BarChart data={skillChartData} margin={{ top: 20, right: 30, left: 20, bottom: 5 }}>
                <CartesianGrid strokeDasharray="3 3" />
                <XAxis 
                  dataKey="name" 
                  angle={-45}
                  textAnchor="end"
                  height={100}
                  fontSize={12}
                />
                <YAxis 
                  domain={[0, 5]}
                  ticks={[1, 2, 3, 4, 5]}
                />
                <Tooltip 
                  formatter={(value: number) => [`${value}段階`, '習熟度']}
                  labelFormatter={(label) => `スキル: ${label}`}
                />
                <Bar 
                  dataKey="proficiency" 
                  fill="#3b82f6"
                  radius={[4, 4, 0, 0]}
                />
              </BarChart>
            </ResponsiveContainer>
          </div>
        </div>

        {/* カテゴリ別分布 */}
        <div className="bg-white p-6 rounded-lg shadow-lg">
          <h3 className="text-xl font-semibold text-gray-800 mb-4">スキルカテゴリ分布</h3>
          <div className="h-80">
            <ResponsiveContainer width="100%" height="100%">
              <PieChart>
                <Pie
                  data={categoryData}
                  cx="50%"
                  cy="50%"
                  labelLine={false}
                  label={({ name, percent }) => `${name} ${((percent as number) * 100).toFixed(0)}%`}
                  outerRadius={80}
                  fill="#8884d8"
                  dataKey="value"
                >
                  {categoryData.map((entry, index) => (
                    <Cell key={`cell-${index}`} fill={COLORS[index % COLORS.length]} />
                  ))}
                </Pie>
                <Tooltip />
              </PieChart>
            </ResponsiveContainer>
          </div>
        </div>
      </div>

      {/* スキル一覧 */}
      <div className="bg-white p-6 rounded-lg shadow-lg mb-8">
        <h3 className="text-xl font-semibold text-gray-800 mb-4">スキル一覧</h3>
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4">
          {data.skills.map((skill, index) => (
            <div key={index} className="border rounded-lg p-4 hover:shadow-md transition-shadow">
              <div className="flex justify-between items-start mb-2">
                <h4 className="font-medium text-gray-800">{skill.name}</h4>
                <span className="text-sm text-gray-500">{skill.category}</span>
              </div>
              <div className="flex items-center space-x-2">
                <div className="flex-1 bg-gray-200 rounded-full h-2">
                  <div
                    className="h-2 rounded-full transition-all duration-300"
                    style={{
                      width: `${(skill.proficiency / 5) * 100}%`,
                      backgroundColor: getProficiencyColor(skill.proficiency)
                    }}
                  />
                </div>
                <span className="text-sm font-medium text-gray-600">{skill.proficiency}/5</span>
              </div>
            </div>
          ))}
        </div>
      </div>

      {/* プロジェクト一覧 */}
      <div className="bg-white p-6 rounded-lg shadow-lg">
        <h3 className="text-xl font-semibold text-gray-800 mb-4">プロジェクト一覧</h3>
        <div className="space-y-4">
          {data.projects.map((project, index) => (
            <div key={index} className="border-l-4 border-blue-500 pl-4 py-2">
              <h4 className="font-medium text-gray-800 mb-1">{project.name}</h4>
              <p className="text-gray-600 mb-2">{project.description}</p>
              {project.technologiesUsed.length > 0 && (
                <div className="flex flex-wrap gap-2">
                  {project.technologiesUsed.map((tech, techIndex) => (
                    <span
                      key={techIndex}
                      className="px-2 py-1 bg-blue-100 text-blue-800 text-xs rounded-full"
                    >
                      {tech}
                    </span>
                  ))}
                </div>
              )}
            </div>
          ))}
        </div>
      </div>
    </div>
  );
};

export default SkillVisualizer;
