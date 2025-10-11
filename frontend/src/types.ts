export interface UserInfo {
  name: string;
  title: string;
  summary: string;
}

export interface Skill {
  name: string;
  category: string;
  proficiency: number; // 1-5の5段階評価
}

export interface Project {
  name: string;
  description: string;
  technologiesUsed: string[];
}

export interface SkillMapData {
  userInfo: UserInfo;
  skills: Skill[];
  projects: Project[];
}

export interface SkillInputFormProps {
  onSubmit: (data: SkillMapData) => void;
}

