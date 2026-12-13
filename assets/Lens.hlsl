Texture2D image : register(t0);
SamplerState s_rkMap : register(s0);
float4 u_lens;
float4 main(float4 pos:SV_POSITION,float2 uv:TEXCOORD0,float3 n:TEXCOORD1,float3 world:TEXCOORD2):SV_TARGET {
    float2 p=uv-.5;
    float3 base=image.Sample(s_rkMap,uv).rgb;
    float edge=smoothstep(.21,.53,dot(p,p));
    float3 glow=0;
    [unroll] for(int i=0;i<8;i++) {
        float a=i*.785398;
        float2 d=float2(cos(a),sin(a))*float2(.004,.007);
        glow+=max(0,image.Sample(s_rkMap,clamp(uv+d,.001,.999)).rgb-.76)*.125;
    }
    base+=glow*.34;
    base*=1-edge*float3(.21,.19,.12);
    return float4(base,1);
}
