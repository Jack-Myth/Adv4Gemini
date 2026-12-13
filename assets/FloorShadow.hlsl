// The mesh is cropped to the receiving surface. Compute coverage in world
// coordinates so clipping against a gap never stretches the shadow.
float4 u_footprint; // center XZ, half extents XZ
float4 u_penumbra; // spread, density, contact shadow
float4 main(float4 pos:SV_POSITION, float2 uv:TEXCOORD0, float3 n:TEXCOORD1, float3 world:TEXCOORD2):SV_TARGET {
    float2 p=world.xz-u_footprint.xy;
    float2 r=u_footprint.zw;
    float coverage;
    if(u_penumbra.z>0) {
        float2 foot=p/r;
        float2 cast=(p-float2(.39,.32)*r)/r;
        coverage=max(exp(-3*dot(foot,foot)),.68*exp(-2.4*dot(cast,cast)));
    } else {
        float2 q=abs(p)-r;
        float d=length(max(q,0))+min(max(q.x,q.y),0);
        coverage=1-smoothstep(-u_penumbra.x,u_penumbra.x,d);
    }
    return float4(.09,.072,.22,coverage*u_penumbra.y);
}
