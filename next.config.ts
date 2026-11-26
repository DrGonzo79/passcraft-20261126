import type {NextConfig} from "next";
const repo=process.env.GITHUB_REPOSITORY?.split("/")[1];
const basePath=process.env.GITHUB_ACTIONS&&repo?`/${repo}`:"";
const config:NextConfig={output:"export",basePath,assetPrefix:basePath,trailingSlash:true,images:{unoptimized:true},allowedDevOrigins:["127.0.0.1"]};
export default config;
