from conan import ConanFile
from conan.tools.cmake import CMakeDeps, CMakeToolchain

class ConanSBOMExampleConan(ConanFile):
    settings = "os", "compiler", "build_type", "arch"
    
    def requirements(self):
        self.requires("fmt/10.2.1")
        self.requires("spdlog/1.12.0")
    
    def generators(self):
        deps = CMakeDeps(self)
        deps.generate()
        tc = CMakeToolchain(self)
        tc.generate()
