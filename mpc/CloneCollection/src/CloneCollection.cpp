#include "mpc_plugin.h"
#include "../../../src/Dsp.h"
#include <cstdio>
class CloneCollection final : public mpc::Plugin {
    jerzy::Engine engine;
    double tempo=120;
    jerzy::Values values() const {
        jerzy::Values p{};
        for(int i=0;i<jerzy::NumParams;++i) p[i]=getNormalised(i);
        return p;
    }
    static mpc::PluginInfo info() {
        mpc::PluginInfo i;
        i.name="Jerzy Clone Collection"; i.vendor="Jerzy Audio";
        i.uniqueId=MPC_FOURCC('J','C','l','C'); i.version=101;
        i.isInstrument=false; i.numInputs=2; i.numOutputs=2;
        return i;
    }
public:
    CloneCollection():mpc::Plugin(info()) {
        using namespace mpc;
        addParam(logParam("rate","Rate",.05f,8.f,float(jerzy::rateHz(.30)),"Hz",2));
        addParam(floatParam("depth","Depth / Range",0,100,45,"%",0));
        addParam(floatParam("mix","Chorus / Vibrato",0,100,50,"%",0));
        addParam(floatParam("color","Color / Feedback",0,100,25,"%",0));
        addParam(floatParam("level","Output",-12,12,0,"dB",1));
        std::vector<std::string> models, divs;
        for(auto& c:jerzy::circuits) models.emplace_back(c.name);
        for(auto& d:jerzy::divisions) divs.emplace_back(d.label);
        addParam(choiceParam("model","Circuit",models,0));
        addParam(floatParam("stereo","Stereo Width",0,100,0,"%",0));
        addParam(boolParam("filter","Filter Matrix",false));
        addParam(boolParam("bypass","Bypass",false));
        addParam(boolParam("sync","Tempo Sync",false));
        addParam(choiceParam("division","Beat Division",divs,7));
    }
    void prepare(double sr,int) override { engine.reset(sr,values()); tempo=120; }
    void reset() override { engine.reset(sampleRate(),values()); tempo=120; }
    void process(mpc::ProcessContext& ctx) override {
        const auto p=values();
        if(ctx.transport.tempoValid && std::isfinite(ctx.transport.bpm) && ctx.transport.bpm>0) tempo=ctx.transport.bpm;
        const bool grid=ctx.transport.playing && ctx.transport.ppqValid && std::isfinite(ctx.transport.ppqPos);
        const double step=tempo/(60*ctx.sampleRate);
        for(int n=0;n<ctx.numFrames;++n) {
            const double l=ctx.numInputs>0?ctx.inputs[0][n]:0.;
            const double r=ctx.numInputs>1?ctx.inputs[1][n]:l;
            const auto y=engine.process(l,r,p,tempo,grid?ctx.transport.ppqPos+n*step:NAN);
            if(ctx.numOutputs==1) ctx.outputs[0][n]=float((y[0]+y[1])*.5);
            else if(ctx.numOutputs>=2) {ctx.outputs[0][n]=float(y[0]);ctx.outputs[1][n]=float(y[1]);}
        }
    }
};
MPC_PLUGIN_ENTRY(CloneCollection)
