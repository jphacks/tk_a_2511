export interface UserInfo {
  name: string;
  title: string;
  summary: string;
  email: string;
}

export interface Skill {
  name: string;
  category: string;
  level: number; // 1-5の5段階評価
  years: number;
  tags: string[];
}

export interface Experience {
  experienceType: string;
  title: string;
  description: string;
  periodStart: string;
  periodEnd: string;
  organization: string;
  tags: string[];
}

export interface SkillMapData {
  userInfo: UserInfo;
  skills: Skill[];
  experiences: Experience[];
}

export interface SkillInputFormProps {
  onSubmit: (data: SkillMapData) => void;
}
